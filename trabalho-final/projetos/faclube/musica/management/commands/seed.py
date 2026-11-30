"""Carrega gêneros, artistas, álbuns, músicas e alguns fãs/votos de exemplo.

python manage.py seed            -> carrega (sem duplicar o que já existe)
python manage.py seed --se-vazio -> só carrega se ainda não houver nenhum artista

A agenda de shows começa vazia de propósito: quem cadastra são os usuários.
"""
import random

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from musica.models import Album, Artista, Genero, Musica, Voto, semana_atual

GENEROS = {"K-pop": "💜", "Trap/Rap": "🎧", "Funk": "🔊", "Pop": "✨", "Sertanejo": "🤠",
           "Forró/Piseiro": "🪗", "Reggaeton": "🔥"}

# nome, gênero, origem, bio, {álbum: (ano, [músicas])}, [singles]
ARTISTAS = [
    ("BTS", "K-pop", "Coreia do Sul", "Grupo sul-coreano que estreou em 2013 e virou fenômeno mundial.",
     {"BE": (2020, ["Life Goes On", "Dynamite"]), "Proof": (2022, ["Yet To Come"])}, ["Butter"]),
    ("BLACKPINK", "K-pop", "Coreia do Sul", "Girl group sul-coreano formado em 2016.",
     {"The Album": (2020, ["How You Like That", "Lovesick Girls"]), "Born Pink": (2022, ["Pink Venom", "Shut Down"])}, []),
    ("Stray Kids", "K-pop", "Coreia do Sul", "Grupo sul-coreano que estreou em 2018 e produz as próprias músicas.",
     {"5-Star": (2023, ["S-Class"]), "ATE": (2024, ["Chk Chk Boom"])}, []),
    ("Matuê", "Trap/Rap", "Fortaleza (CE)", "Rapper cearense, um dos nomes mais ouvidos do trap brasileiro.",
     {"Máquina do Tempo": (2020, ["Kenny G", "Quer Voar"])}, []),
    ("Veigh", "Trap/Rap", "Brasil", "Rapper da nova geração do trap nacional.", {}, ["Novo Balanço"]),
    ("Anitta", "Funk", "Rio de Janeiro (RJ)", "Cantora carioca que levou o funk para as paradas do mundo.",
     {"Versions of Me": (2022, ["Envolver", "Boys Don't Cry"]), "Funk Generation": (2024, ["Funk Rave"])}, []),
    ("Ludmilla", "Funk", "Rio de Janeiro (RJ)", "Cantora carioca do funk e do pagode.", {}, ["Rainha da Favela"]),
    ("Taylor Swift", "Pop", "Estados Unidos", "Cantora e compositora norte-americana.",
     {"1989": (2014, ["Blank Space", "Shake It Off"]), "Midnights": (2022, ["Anti-Hero"]),
      "The Life of a Showgirl": (2025, ["The Fate of Ophelia"])}, []),
    ("Billie Eilish", "Pop", "Estados Unidos", "Cantora norte-americana que compõe com o irmão, Finneas.",
     {"Hit Me Hard and Soft": (2024, ["Birds of a Feather", "Lunch"])}, []),
    ("Sabrina Carpenter", "Pop", "Estados Unidos", "Cantora e atriz norte-americana.",
     {"Short n' Sweet": (2024, ["Espresso", "Please Please Please"])}, []),
    ("Olivia Rodrigo", "Pop", "Estados Unidos", "Cantora e compositora norte-americana.",
     {"SOUR": (2021, ["drivers license", "good 4 u"]), "GUTS": (2023, ["vampire"])}, []),
    ("Bad Bunny", "Reggaeton", "Porto Rico", "Cantor porto-riquenho, um dos mais ouvidos do mundo.",
     {"Un Verano Sin Ti": (2022, ["Tití Me Preguntó", "Me Porto Bonito"]), "Debí Tirar Más Fotos": (2025, ["DtMF"])}, []),
    ("Jão", "Pop", "São Paulo", "Cantor e compositor do pop brasileiro.",
     {"Super": (2023, ["Me Lambe", "Alinhamento Milenar"])}, []),
    ("Luísa Sonza", "Pop", "Rio Grande do Sul", "Cantora gaúcha do pop brasileiro.",
     {"Escândalo Íntimo": (2023, ["Chico"])}, []),
    ("Ana Castela", "Sertanejo", "Mato Grosso do Sul", "A 'boiadeira' que levou o agronejo para as paradas.", {},
     ["Pipoco", "Nosso Quadro"]),
    ("Henrique & Juliano", "Sertanejo", "Tocantins", "Dupla de irmãos do sertanejo.", {}, ["Liberdade Provisória"]),
    ("João Gomes", "Forró/Piseiro", "Pernambuco", "Cantor pernambucano que popularizou o piseiro.", {},
     ["Meu Pedaço de Pecado"]),
    ("Wesley Safadão", "Forró/Piseiro", "Fortaleza (CE)", "Cantor cearense do forró.", {}, ["Ar-Condicionado no 15"]),
]

FAS = ["kpopper_do_lab", "trap_ce", "swiftie_sudo", "forrozeiro_root", "pop_girl_404"]


class Command(BaseCommand):
    help = "Carrega artistas, álbuns, músicas e fãs de exemplo"

    def add_arguments(self, parser):
        parser.add_argument("--se-vazio", action="store_true", help="só carrega se não houver nenhum artista")

    def handle(self, *args, **opts):
        if opts["se_vazio"] and Artista.objects.exists():
            self.stdout.write("   banco já tem dados: nada a carregar")
            return

        generos = {n: Genero.objects.get_or_create(nome=n, defaults={"emoji": e})[0] for n, e in GENEROS.items()}
        for nome, genero, origem, bio, albuns, singles in ARTISTAS:
            artista, _ = Artista.objects.get_or_create(
                nome=nome, defaults=dict(genero=generos[genero], origem=origem, bio=bio))
            for titulo, (ano, musicas) in albuns.items():
                album, _ = Album.objects.get_or_create(artista=artista, titulo=titulo, defaults={"ano": ano})
                for m in musicas:
                    Musica.objects.get_or_create(artista=artista, titulo=m, defaults={"album": album})
            for m in singles:
                Musica.objects.get_or_create(artista=artista, titulo=m)

        User = get_user_model()
        sorteio = random.Random(2026)
        artistas = list(Artista.objects.all())
        musicas = list(Musica.objects.all())
        for nome in FAS:
            user, novo = User.objects.get_or_create(username=nome)
            if novo:
                user.set_unusable_password()
                user.save()
            for a in sorteio.sample(artistas, 4):
                a.seguidores.add(user)
            Voto.objects.get_or_create(usuario=user, semana=semana_atual(),
                                       defaults={"musica": sorteio.choice(musicas)})

        self.stdout.write(self.style.SUCCESS(
            f"   {Artista.objects.count()} artistas e {Musica.objects.count()} músicas carregados"))
