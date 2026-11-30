"""Carrega as coleções iniciais e alguns colecionadores de exemplo.

python manage.py seed            -> carrega (sem duplicar o que já existe)
python manage.py seed --se-vazio -> só carrega se ainda não houver nenhuma figurinha
"""
import random

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from album.models import Colecao, Figurinha, Posse, Troca

C, B, L = "comum", "brilhante", "lendaria"

COLECOES = {
    ("Heróis dos Animes", "🍥", "Os protagonistas (e alguns rivais) mais famosos dos animes."): [
        ("Goku", "Dragon Ball", L), ("Naruto", "Naruto", B), ("Luffy", "One Piece", L), ("Zoro", "One Piece", C),
        ("Tanjiro", "Demon Slayer", C), ("Nezuko", "Demon Slayer", C), ("Gojo", "Jujutsu Kaisen", L),
        ("Itadori", "Jujutsu Kaisen", C), ("Deku", "My Hero Academia", C), ("Bakugo", "My Hero Academia", C),
        ("Eren", "Attack on Titan", C), ("Mikasa", "Attack on Titan", C), ("Levi", "Attack on Titan", B),
        ("Light", "Death Note", C), ("L", "Death Note", B), ("Edward Elric", "Fullmetal Alchemist", C),
        ("Saitama", "One Punch Man", B), ("Anya", "Spy x Family", C), ("Denji", "Chainsaw Man", C),
        ("Frieren", "Frieren", B), ("Sung Jin-woo", "Solo Leveling", B), ("Gon", "Hunter x Hunter", C),
        ("Killua", "Hunter x Hunter", C), ("Hinata Shoyo", "Haikyuu!!", C),
    ],
    ("Lendas do Futebol", "⚽", "Craques que marcaram a história do futebol."): [
        ("Pelé", "Brasil", L), ("Garrincha", "Brasil", B), ("Zico", "Brasil", C), ("Romário", "Brasil", B),
        ("Ronaldo Fenômeno", "Brasil", L), ("Ronaldinho", "Brasil", B), ("Rivaldo", "Brasil", C),
        ("Kaká", "Brasil", C), ("Cafu", "Brasil", C), ("Roberto Carlos", "Brasil", C), ("Marta", "Brasil", L),
        ("Formiga", "Brasil", C), ("Sócrates", "Brasil", C), ("Rogério Ceni", "Brasil", C), ("Neymar", "Brasil", B),
        ("Vini Jr.", "Brasil", B), ("Messi", "Argentina", L), ("Maradona", "Argentina", B),
        ("Cristiano Ronaldo", "Portugal", B), ("Zidane", "França", B), ("Mbappé", "França", C),
        ("Haaland", "Noruega", C), ("Cruyff", "Holanda", C), ("Beckenbauer", "Alemanha", C),
    ],
    ("Turma Docker", "🐳", "A coleção oficial da disciplina. Quem completa domina o Trabalho Final!"): [
        ("Baleia Moby", "Docker", L), ("Imagem", "Docker", C), ("Container", "Docker", C), ("Dockerfile", "Build", C),
        ("Volume", "Persistência", B), ("Rede bridge", "Redes", C), ("Compose", "Orquestração", B),
        ("PostgreSQL", "Banco", C), ("Crontab", "Linux", B), ("pg_dump", "Backup", C), ("rclone", "Nuvem", B),
        ("Restore", "Backup", L),
    ],
}

COLECIONADORES = ["colecionador_01", "troca_tudo", "album_completo_ja", "figurinha_rara"]


class Command(BaseCommand):
    help = "Carrega coleções, figurinhas e colecionadores de exemplo"

    def add_arguments(self, parser):
        parser.add_argument("--se-vazio", action="store_true", help="só carrega se não houver nenhuma figurinha")

    def handle(self, *args, **opts):
        if opts["se_vazio"] and Figurinha.objects.exists():
            self.stdout.write("   banco já tem dados: nada a carregar")
            return

        for (nome, emoji, desc), figs in COLECOES.items():
            col, _ = Colecao.objects.get_or_create(nome=nome, defaults={"emoji": emoji, "descricao": desc})
            for num, (fig, grupo, rar) in enumerate(figs, 1):
                Figurinha.objects.get_or_create(colecao=col, numero=num,
                                                defaults={"nome": fig, "grupo": grupo, "raridade": rar})

        User = get_user_model()
        sorteio = random.Random(2026)
        todas = list(Figurinha.objects.all())
        pesos = [Figurinha.PESO[f.raridade] for f in todas]
        usuarios = []
        for nome in COLECIONADORES:
            user, novo = User.objects.get_or_create(username=nome)
            usuarios.append(user)
            if not novo:
                continue
            user.set_unusable_password()
            user.save()
            for f in sorteio.choices(todas, weights=pesos, k=40):
                posse, criada = Posse.objects.get_or_create(usuario=user, figurinha=f)
                if not criada:
                    posse.quantidade += 1
                    posse.save()

        # Uma proposta de troca pendente, para a tela de trocas não começar vazia
        a, b = usuarios[0], usuarios[1]
        ra = Posse.objects.filter(usuario=a, quantidade__gt=1).first()
        rb = Posse.objects.filter(usuario=b, quantidade__gt=1).exclude(figurinha=ra.figurinha if ra else None).first()
        if ra and rb and not Troca.objects.exists():
            Troca.objects.create(ofertante=a, destinatario=b, oferece=ra.figurinha, pede=rb.figurinha)

        self.stdout.write(self.style.SUCCESS(
            f"   {Colecao.objects.count()} coleções e {Figurinha.objects.count()} figurinhas carregadas"))
