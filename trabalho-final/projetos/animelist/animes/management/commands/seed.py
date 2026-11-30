"""Carrega o catálogo inicial de animes e algumas listas de exemplo.

python manage.py seed            -> carrega (sem duplicar o que já existe)
python manage.py seed --se-vazio -> só carrega se ainda não houver nenhum anime
"""
import random

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from animes.models import Anime, Genero, ItemLista

# título, título original, ano, estúdio, episódios, exibição, gêneros, sinopse
ANIMES = [
    ("Naruto", "ナルト", 2002, "Pierrot", 220, "finalizado", ["Ação", "Aventura", "Shonen"],
     "Um garoto barulhento e rejeitado pela vila sonha em se tornar Hokage, o ninja mais forte de todos."),
    ("One Piece", "ワンピース", 1999, "Toei Animation", 1100, "em_exibicao", ["Aventura", "Comédia", "Shonen"],
     "Luffy e seu bando de piratas cruzam os mares atrás do tesouro lendário que fará dele o Rei dos Piratas."),
    ("Attack on Titan", "Shingeki no Kyojin", 2013, "Wit Studio / MAPPA", 89, "finalizado", ["Ação", "Drama", "Fantasia sombria"],
     "A humanidade vive cercada por muralhas gigantes para se proteger dos titãs, até o dia em que uma delas cai."),
    ("Demon Slayer", "Kimetsu no Yaiba", 2019, "ufotable", 63, "em_exibicao", ["Ação", "Sobrenatural", "Shonen"],
     "Depois de perder a família, Tanjiro vira caçador de demônios para salvar a irmã, que foi transformada em um."),
    ("Jujutsu Kaisen", "呪術廻戦", 2020, "MAPPA", 47, "em_exibicao", ["Ação", "Sobrenatural", "Shonen"],
     "Um estudante engole um objeto amaldiçoado e entra no mundo dos feiticeiros que combatem maldições."),
    ("My Hero Academia", "Boku no Hero Academia", 2016, "Bones", 170, "finalizado", ["Ação", "Escolar", "Super-heróis"],
     "Num mundo onde quase todos têm superpoderes, um garoto sem poder nenhum quer ser o maior dos heróis."),
    ("Death Note", "デスノート", 2006, "Madhouse", 37, "finalizado", ["Suspense", "Psicológico", "Sobrenatural"],
     "Um estudante encontra um caderno capaz de matar quem tiver o nome escrito nele e decide 'limpar' o mundo."),
    ("Fullmetal Alchemist: Brotherhood", "Hagane no Renkinjutsushi", 2009, "Bones", 64, "finalizado",
     ["Aventura", "Fantasia", "Drama"],
     "Dois irmãos alquimistas pagam caro por uma tentativa proibida e partem em busca da Pedra Filosofal."),
    ("Dragon Ball Z", "ドラゴンボールZ", 1989, "Toei Animation", 291, "finalizado", ["Ação", "Artes marciais", "Shonen"],
     "Goku e seus amigos enfrentam guerreiros cada vez mais poderosos para proteger a Terra."),
    ("Spy x Family", "スパイファミリー", 2022, "Wit Studio / CloverWorks", 37, "em_exibicao", ["Comédia", "Ação", "Família"],
     "Um espião monta uma família de mentira para uma missão, sem saber que a esposa é assassina e a filha lê mentes."),
    ("Chainsaw Man", "チェンソーマン", 2022, "MAPPA", 12, "em_exibicao", ["Ação", "Terror", "Shonen"],
     "Denji, afundado em dívidas, se funde ao seu cachorro-motosserra e vira caçador de demônios."),
    ("Frieren", "Sousou no Frieren", 2023, "Madhouse", 28, "em_exibicao", ["Fantasia", "Aventura", "Drama"],
     "Depois que a aventura termina, uma maga elfa percebe quanto tempo perdeu sem conhecer os companheiros."),
    ("Solo Leveling", "Ore dake Level Up na Ken", 2024, "A-1 Pictures", 25, "em_exibicao", ["Ação", "Fantasia"],
     "O caçador mais fraco do mundo ganha um sistema misterioso que o deixa subir de nível sozinho."),
    ("Hunter x Hunter", "ハンター×ハンター", 2011, "Madhouse", 148, "finalizado", ["Aventura", "Ação", "Shonen"],
     "Gon sai de casa para virar Hunter e encontrar o pai que o deixou ainda bebê."),
    ("Haikyuu!!", "ハイキュー!!", 2014, "Production I.G", 85, "finalizado", ["Esporte", "Escolar", "Comédia"],
     "Um jogador baixinho e um levantador genial e difícil de lidar precisam virar dupla no vôlei do colégio."),
    ("Blue Lock", "ブルーロック", 2022, "Eight Bit", 38, "em_exibicao", ["Esporte", "Ação"],
     "Trezentos atacantes são trancados num programa radical para formar o centroavante mais egoísta do Japão."),
    ("Dandadan", "ダンダダン", 2024, "Science SARU", 24, "em_exibicao", ["Comédia", "Sobrenatural", "Ação"],
     "Uma garota que acredita em fantasmas e um garoto que acredita em alienígenas descobrem que os dois existem."),
    ("One Punch Man", "ワンパンマン", 2015, "Madhouse / J.C.Staff", 36, "em_exibicao", ["Ação", "Comédia", "Super-heróis"],
     "Saitama é tão forte que vence qualquer inimigo com um soco — e isso virou o problema da vida dele."),
    ("Kaiju No. 8", "怪獣8号", 2024, "Production I.G", 23, "em_exibicao", ["Ação", "Ficção científica"],
     "Um limpador de restos de monstros ganha o poder de virar um deles e tenta entrar para a defesa do país."),
    ("Oshi no Ko", "推しの子", 2023, "Doga Kobo", 35, "em_exibicao", ["Drama", "Mistério", "Idol"],
     "Bastidores sombrios da indústria do entretenimento japonês, contados a partir da vida de uma idol."),
]

USUARIOS_EXEMPLO = ["kuroneko", "nakama42", "otaku_do_lab", "sensei_docker"]


class Command(BaseCommand):
    help = "Carrega animes, gêneros e listas de exemplo"

    def add_arguments(self, parser):
        parser.add_argument("--se-vazio", action="store_true", help="só carrega se não houver nenhum anime")

    def handle(self, *args, **opts):
        if opts["se_vazio"] and Anime.objects.exists():
            self.stdout.write("   banco já tem dados: nada a carregar")
            return

        for titulo, original, ano, estudio, eps, exib, generos, sinopse in ANIMES:
            anime, _ = Anime.objects.get_or_create(
                titulo=titulo,
                defaults=dict(titulo_original=original, ano=ano, estudio=estudio, episodios=eps,
                              exibicao=exib, sinopse=sinopse),
            )
            anime.generos.add(*[Genero.objects.get_or_create(nome=g)[0] for g in generos])

        # Algumas listas de exemplo para o ranking não começar vazio
        User = get_user_model()
        sorteio = random.Random(2026)
        animes = list(Anime.objects.all())
        for nome in USUARIOS_EXEMPLO:
            user, criado = User.objects.get_or_create(username=nome)
            if criado:
                user.set_unusable_password()
                user.save()
            for anime in sorteio.sample(animes, 8):
                status = sorteio.choice(["assistindo", "completo", "completo", "quero", "dropado"])
                vistos = anime.episodios if status == "completo" else sorteio.randint(0, anime.episodios // 2)
                nota = sorteio.randint(6, 10) if status in ("completo", "assistindo") else None
                ItemLista.objects.get_or_create(
                    usuario=user, anime=anime, defaults=dict(status=status, episodios_vistos=vistos, nota=nota)
                )

        self.stdout.write(self.style.SUCCESS(f"   {Anime.objects.count()} animes no catálogo"))
