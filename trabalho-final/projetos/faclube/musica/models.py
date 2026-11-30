from django.conf import settings
from django.db import models
from django.utils import timezone


def semana_atual():
    """Identificador da semana do ano, ex.: 2026-S48."""
    ano, semana, _ = timezone.localdate().isocalendar()
    return f"{ano}-S{semana:02d}"


class Genero(models.Model):
    nome = models.CharField(max_length=40, unique=True)
    emoji = models.CharField(max_length=4, default="🎵")

    class Meta:
        ordering = ["nome"]
        verbose_name = "gênero"

    def __str__(self):
        return self.nome


class Artista(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    genero = models.ForeignKey(Genero, on_delete=models.PROTECT, related_name="artistas", verbose_name="gênero")
    origem = models.CharField(max_length=80, help_text="Cidade ou país")
    bio = models.TextField(blank=True)
    foto = models.ImageField(upload_to="artistas/", blank=True)
    seguidores = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="seguindo", blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome

    def iniciais(self):
        palavras = self.nome.replace("&", "").split()
        if len(palavras) == 1:
            return palavras[0][:3].upper() if palavras[0].isupper() else palavras[0][:2].upper()
        return "".join(p[0] for p in palavras[:2]).upper()


class Album(models.Model):
    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name="albuns")
    titulo = models.CharField("título", max_length=120)
    ano = models.PositiveIntegerField()
    capa = models.ImageField(upload_to="albuns/", blank=True)

    class Meta:
        ordering = ["-ano"]
        verbose_name = "álbum"
        verbose_name_plural = "álbuns"

    def __str__(self):
        return f"{self.titulo} ({self.ano})"


class Musica(models.Model):
    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name="musicas")
    album = models.ForeignKey(Album, on_delete=models.SET_NULL, null=True, blank=True, related_name="musicas",
                              help_text="Deixe vazio se for single")
    titulo = models.CharField("título", max_length=120)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "música"

    def __str__(self):
        return f"{self.titulo} — {self.artista}"


class Show(models.Model):
    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name="shows")
    cidade = models.CharField(max_length=80)
    local = models.CharField(max_length=120)
    data = models.DateTimeField()
    cadastrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)

    class Meta:
        ordering = ["data"]

    def __str__(self):
        return f"{self.artista} em {self.cidade}"


class Voto(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    musica = models.ForeignKey(Musica, on_delete=models.CASCADE, related_name="votos")
    semana = models.CharField(max_length=10, default=semana_atual)
    criado_em = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("usuario", "semana")]   # um voto por pessoa por semana

    def __str__(self):
        return f"{self.usuario} votou em {self.musica} ({self.semana})"
