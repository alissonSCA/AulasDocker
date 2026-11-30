"""Carrega os 18 tipos, uma Pokédex inicial e alguns times de exemplo.

python manage.py seed            -> carrega (sem duplicar o que já existe)
python manage.py seed --se-vazio -> só carrega se ainda não houver nenhum pokémon
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from pokemons.batalha import simular
from pokemons.models import Batalha, MembroTime, Pokemon, Time, Tipo
from pokemons.tabela_tipos import TIPOS

# número, nome, tipo 1, tipo 2, HP, ataque, defesa, velocidade, descrição
POKEMONS = [
    (1, "Bulbasaur", "Planta", "Venenoso", 45, 49, 49, 45, "Carrega nas costas um bulbo que cresce junto com ele."),
    (2, "Ivysaur", "Planta", "Venenoso", 60, 62, 63, 60, "O bulbo já virou um botão prestes a florescer."),
    (3, "Venusaur", "Planta", "Venenoso", 80, 82, 83, 80, "A flor nas costas espalha um perfume calmante."),
    (4, "Charmander", "Fogo", None, 39, 52, 43, 65, "A chama na ponta da cauda mostra como ele está se sentindo."),
    (5, "Charmeleon", "Fogo", None, 58, 64, 58, 80, "Fica bem mais esquentado depois de evoluir."),
    (6, "Charizard", "Fogo", "Voador", 78, 84, 78, 100, "Voa alto procurando adversários à altura."),
    (7, "Squirtle", "Água", None, 44, 48, 65, 43, "Se esconde no casco e revida com jatos de água."),
    (8, "Wartortle", "Água", None, 59, 63, 80, 58, "A cauda peluda é símbolo de vida longa."),
    (9, "Blastoise", "Água", None, 79, 83, 100, 78, "Tem canhões de água saindo do casco."),
    (12, "Butterfree", "Inseto", "Voador", 60, 45, 50, 70, "Bate as asas soltando um pó que dá sono."),
    (16, "Pidgey", "Normal", "Voador", 40, 45, 40, 56, "Muito comum nas trilhas e matas."),
    (25, "Pikachu", "Elétrico", None, 35, 55, 40, 90, "Guarda eletricidade nas bochechas."),
    (26, "Raichu", "Elétrico", None, 60, 90, 55, 110, "Uma descarga dele derruba um elefante."),
    (37, "Vulpix", "Fogo", None, 38, 41, 40, 65, "Nasce com uma cauda e ganha mais com o tempo."),
    (38, "Ninetales", "Fogo", None, 73, 76, 75, 100, "Dizem que vive mais de mil anos."),
    (39, "Jigglypuff", "Normal", "Fada", 115, 45, 20, 20, "A cantoria dele faz qualquer plateia dormir."),
    (52, "Meowth", "Normal", None, 40, 45, 35, 90, "Adora objetos brilhantes, principalmente moedas."),
    (54, "Psyduck", "Água", None, 50, 52, 48, 55, "Vive com dor de cabeça, e aí os poderes aparecem."),
    (58, "Growlithe", "Fogo", None, 55, 70, 45, 60, "Fiel e corajoso, defende o território latindo."),
    (59, "Arcanine", "Fogo", None, 90, 110, 80, 95, "Corre tão rápido que parece voar."),
    (63, "Abra", "Psíquico", None, 25, 20, 15, 90, "Dorme 18 horas por dia e se teletransporta no perigo."),
    (65, "Alakazam", "Psíquico", None, 55, 50, 45, 120, "Tem um QI altíssimo e lembra de tudo."),
    (66, "Machop", "Lutador", None, 70, 80, 50, 35, "Treina o dia inteiro levantando pedras."),
    (68, "Machamp", "Lutador", None, 90, 130, 80, 55, "Com quatro braços, dá mil socos em dois segundos."),
    (74, "Geodude", "Pedra", "Terrestre", 40, 80, 100, 20, "Parece uma pedra comum no meio da trilha."),
    (94, "Gengar", "Fantasma", "Venenoso", 60, 65, 60, 110, "Se esconde na sombra das pessoas."),
    (95, "Onix", "Pedra", "Terrestre", 35, 45, 160, 70, "Cava túneis enormes debaixo da terra."),
    (104, "Cubone", "Terrestre", None, 50, 50, 95, 35, "Usa um capacete de osso e não tira por nada."),
    (123, "Scyther", "Inseto", "Voador", 70, 110, 80, 105, "As lâminas dos braços cortam qualquer coisa."),
    (129, "Magikarp", "Água", None, 20, 10, 55, 80, "Fraco... por enquanto."),
    (130, "Gyarados", "Água", "Voador", 95, 125, 79, 81, "A evolução mais assustadora de todas."),
    (131, "Lapras", "Água", "Gelo", 130, 85, 80, 60, "Leva pessoas nas costas atravessando o mar."),
    (132, "Ditto", "Normal", None, 48, 48, 48, 48, "Copia a forma de qualquer um que estiver na frente."),
    (133, "Eevee", "Normal", None, 55, 55, 50, 55, "Pode evoluir de vários jeitos diferentes."),
    (134, "Vaporeon", "Água", None, 130, 65, 60, 65, "Consegue se dissolver na água."),
    (135, "Jolteon", "Elétrico", None, 65, 65, 60, 130, "Os pelos ficam espetados como agulhas."),
    (136, "Flareon", "Fogo", None, 65, 130, 60, 65, "A chama interna passa dos 800 graus."),
    (143, "Snorlax", "Normal", None, 160, 110, 65, 30, "Come uma montanha de comida e dorme em seguida."),
    (147, "Dratini", "Dragão", None, 41, 64, 45, 50, "Por muito tempo foi considerado uma lenda."),
    (149, "Dragonite", "Dragão", "Voador", 91, 134, 95, 80, "Dá a volta ao mundo em poucas horas."),
    (150, "Mewtwo", "Psíquico", None, 106, 110, 90, 130, "Criado em laboratório, é um dos mais fortes que existem."),
    (151, "Mew", "Psíquico", None, 100, 100, 100, 100, "Raríssimo. Dizem que tem o DNA de todos os outros."),
    (197, "Umbreon", "Sombrio", None, 95, 65, 110, 65, "Os anéis do corpo brilham na noite de lua."),
    (448, "Lucario", "Lutador", "Metálico", 70, 110, 70, 90, "Sente e controla a aura dos seres vivos."),
    (700, "Sylveon", "Fada", None, 95, 65, 65, 60, "Usa as fitas para acalmar quem está brigando."),
]

TIMES_EXEMPLO = {
    "ash_lab": ("Equipe Kanto", ["Pikachu", "Charizard", "Snorlax", "Lapras", "Bulbasaur", "Squirtle"]),
    "misty_dev": ("Maré Alta", ["Gyarados", "Vaporeon", "Psyduck", "Lapras", "Blastoise"]),
    "brock_ops": ("Rocha Firme", ["Onix", "Geodude", "Machamp", "Cubone", "Arcanine"]),
}


class Command(BaseCommand):
    help = "Carrega tipos, pokémons e times de exemplo"

    def add_arguments(self, parser):
        parser.add_argument("--se-vazio", action="store_true", help="só carrega se não houver nenhum pokémon")

    def handle(self, *args, **opts):
        if opts["se_vazio"] and Pokemon.objects.exists():
            self.stdout.write("   banco já tem dados: nada a carregar")
            return

        tipos = {}
        for nome, cor in TIPOS:
            tipos[nome], _ = Tipo.objects.get_or_create(nome=nome, defaults={"cor": cor})

        for num, nome, t1, t2, hp, atk, df, vel, desc in POKEMONS:
            Pokemon.objects.get_or_create(
                numero=num,
                defaults=dict(nome=nome, tipo1=tipos[t1], tipo2=tipos[t2] if t2 else None, hp=hp, ataque=atk,
                              defesa=df, velocidade=vel, descricao=desc),
            )

        User = get_user_model()
        criados = []
        for usuario, (nome_time, membros) in TIMES_EXEMPLO.items():
            user, novo = User.objects.get_or_create(username=usuario)
            if novo:
                user.set_unusable_password()
                user.save()
            time, novo_time = Time.objects.get_or_create(nome=nome_time, treinador=user)
            if novo_time:
                for i, nome in enumerate(membros, 1):
                    MembroTime.objects.create(time=time, pokemon=Pokemon.objects.get(nome=nome), ordem=i)
                criados.append(time)

        # Duas batalhas de exemplo para o ranking não começar vazio
        if len(criados) == 3 and not Batalha.objects.exists():
            for a, b in ((criados[0], criados[1]), (criados[1], criados[2])):
                venc, pa, pb, rel = simular(a, b, semente=7)
                Batalha.objects.create(time_a=a, time_b=b, vencedor=venc, pontos_a=pa, pontos_b=pb, relatorio=rel)
                perd = b if venc == a else a
                venc.vitorias += 1
                perd.derrotas += 1
                venc.save()
                perd.save()

        self.stdout.write(self.style.SUCCESS(f"   {Pokemon.objects.count()} pokémons na Pokédex"))
