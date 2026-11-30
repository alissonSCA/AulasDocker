"""Carrega os personagens originais do Gacha Quest e alguns jogadores de exemplo.

python manage.py seed            -> carrega (sem duplicar o que já existe)
python manage.py seed --se-vazio -> só carrega se ainda não houver nenhum personagem
"""
import random

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from gacha import regras
from gacha.models import Copia, Jogador, Personagem

# nome, classe, elemento, estrelas, ataque, defesa, hp, descrição
PERSONAGENS = [
    ("Aurora Valente", "mago", "luz", 5, 128, 70, 210, "Arquimaga que guarda o farol do fim do mundo."),
    ("Kaiser Ignis", "guerreiro", "fogo", 5, 122, 95, 260, "Cavaleiro de armadura incandescente; nunca recua."),
    ("Nyx Sombraluna", "ladino", "sombra", 5, 135, 60, 190, "Ninguém a vê chegar. Todos a veem ir embora."),
    ("Maré Celeste", "curandeiro", "agua", 5, 95, 90, 300, "Sacerdotisa capaz de curar um exército inteiro."),
    ("Brisa Ventania", "arqueiro", "vento", 4, 92, 55, 170, "Acerta uma moeda no ar a cem metros."),
    ("Bastião de Pedra", "guerreiro", "terra", 4, 70, 110, 240, "Um escudo vivo para os companheiros."),
    ("Faísca", "mago", "fogo", 4, 98, 45, 150, "Aprendiz prodígio que vive explodindo o laboratório."),
    ("Lírio d'Água", "curandeiro", "agua", 4, 65, 70, 220, "Canta e as feridas se fecham."),
    ("Corvo Noturno", "arqueiro", "sombra", 4, 95, 50, 160, "Caçador de recompensas da cidade baixa."),
    ("Sol Dourado", "guerreiro", "luz", 4, 88, 85, 200, "Paladino que acredita que todo mundo merece uma chance."),
    ("Duna", "ladino", "terra", 4, 90, 60, 170, "Conhece todos os atalhos do deserto."),
    ("Ciclone", "mago", "vento", 4, 96, 50, 155, "Controla tempestades — e o próprio humor, nem tanto."),
    ("Aprendiz de Fogo", "mago", "fogo", 3, 58, 30, 110, "Ainda está aprendendo a não queimar o próprio chapéu."),
    ("Escudeiro da Vila", "guerreiro", "terra", 3, 45, 65, 150, "Carrega o escudo do pai com orgulho."),
    ("Arqueira Novata", "arqueiro", "vento", 3, 55, 35, 105, "Treina todo dia no campo atrás da escola."),
    ("Monge da Montanha", "guerreiro", "luz", 3, 52, 55, 130, "Medita mais do que luta. Mas luta bem."),
    ("Ladrãozinho", "ladino", "sombra", 3, 57, 30, 100, "Diz que só 'pegou emprestado'."),
    ("Curandeiro Errante", "curandeiro", "agua", 3, 40, 45, 150, "Viaja de vila em vila com uma maleta de ervas."),
    ("Guarda do Portão", "guerreiro", "terra", 3, 48, 62, 140, "Ninguém passa sem dizer a senha."),
    ("Maga do Bairro", "mago", "luz", 3, 60, 28, 100, "Faz feitiços por encomenda. Aceita pix."),
    ("Caçador da Floresta", "arqueiro", "terra", 3, 56, 38, 115, "Conhece o nome de todas as árvores."),
    ("Pescador Valente", "guerreiro", "agua", 3, 50, 50, 135, "Já enfrentou um peixe do tamanho de um barco."),
    ("Bardo Desafinado", "curandeiro", "vento", 3, 38, 40, 125, "A música é ruim, mas a cura funciona."),
    ("Ferreiro Forte", "guerreiro", "fogo", 3, 54, 58, 140, "Forja as espadas de todos os heróis da cidade."),
]

JOGADORES = {"invocador_supremo": 40, "f2p_raiz": 20, "sortudo_da_turma": 30}


class Command(BaseCommand):
    help = "Carrega personagens e jogadores de exemplo"

    def add_arguments(self, parser):
        parser.add_argument("--se-vazio", action="store_true", help="só carrega se não houver nenhum personagem")

    def handle(self, *args, **opts):
        if opts["se_vazio"] and Personagem.objects.exists():
            self.stdout.write("   banco já tem dados: nada a carregar")
            return

        for nome, classe, elem, est, atk, df, hp, desc in PERSONAGENS:
            Personagem.objects.get_or_create(nome=nome, defaults=dict(
                classe=classe, elemento=elem, estrelas=est, ataque=atk, defesa=df, hp=hp, descricao=desc))

        User = get_user_model()
        sorteio = random.Random(2026)
        for nome, invocacoes in JOGADORES.items():
            user, novo = User.objects.get_or_create(username=nome)
            if not novo:
                continue
            user.set_unusable_password()
            user.save()
            j = Jogador.de(user)
            j.moedas = regras.CUSTO * invocacoes
            j.save()
            regras.invocar(j, invocacoes, sorte=sorteio)
            melhores = j.copias.order_by("-personagem__estrelas", "-quantidade")[:4]
            Copia.objects.filter(pk__in=[c.pk for c in melhores]).update(na_equipe=True)
            for _ in range(6):
                regras.desafiar_torre(j, sorte=sorteio)

        self.stdout.write(self.style.SUCCESS(f"   {Personagem.objects.count()} personagens carregados"))
