from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Avg


class Genero(models.Model):
    nome = models.CharField(max_length=40, unique=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Anime(models.Model):
    EXIBICAO = [("em_exibicao", "Em exibição"), ("finalizado", "Finalizado")]

    titulo = models.CharField(max_length=120, unique=True)
    titulo_original = models.CharField("título original", max_length=120, blank=True)
    ano = models.PositiveIntegerField("ano de estreia")
    estudio = models.CharField("estúdio", max_length=80)
    episodios = models.PositiveIntegerField("episódios", default=12)
    exibicao = models.CharField("exibição", max_length=20, choices=EXIBICAO, default="finalizado")
    generos = models.ManyToManyField(Genero, related_name="animes", blank=True, verbose_name="gêneros")
    sinopse = models.TextField()
    capa = models.ImageField(upload_to="capas/", blank=True)
    cadastrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["titulo"]

    def __str__(self):
        return self.titulo

    def iniciais(self):
        palavras = self.titulo.split()
        if len(palavras) == 1:
            return palavras[0][:2].upper()
        return "".join(p[0] for p in palavras[:2]).upper()

    def media(self):
        return self.itens.exclude(nota=None).aggregate(m=Avg("nota"))["m"]


class ItemLista(models.Model):
    STATUS = [
        ("assistindo", "Assistindo"),
        ("completo", "Completo"),
        ("quero", "Quero assistir"),
        ("dropado", "Dropado"),
    ]
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lista")
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name="itens")
    status = models.CharField(max_length=20, choices=STATUS, default="quero")
    episodios_vistos = models.PositiveIntegerField("episódios vistos", default=0)
    nota = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(10)], help_text="De 1 a 10"
    )
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("usuario", "anime")]
        verbose_name = "item da lista"
        verbose_name_plural = "itens das listas"

    def __str__(self):
        return f"{self.usuario} · {self.anime} ({self.get_status_display()})"


class Resenha(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name="resenhas")
    texto = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"Resenha de {self.usuario} sobre {self.anime}"
