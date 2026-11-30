from django.conf import settings
from django.db import models


class Colecao(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    descricao = models.CharField("descrição", max_length=200, blank=True)
    emoji = models.CharField(max_length=4, default="⭐")

    class Meta:
        ordering = ["nome"]
        verbose_name = "coleção"
        verbose_name_plural = "coleções"

    def __str__(self):
        return self.nome


class Figurinha(models.Model):
    RARIDADES = [("comum", "Comum"), ("brilhante", "Brilhante"), ("lendaria", "Lendária")]
    PESO = {"comum": 80, "brilhante": 17, "lendaria": 3}   # chance de sair no pacotinho

    colecao = models.ForeignKey(Colecao, on_delete=models.CASCADE, related_name="figurinhas", verbose_name="coleção")
    numero = models.PositiveIntegerField("número")
    nome = models.CharField(max_length=60)
    grupo = models.CharField(max_length=60, help_text="Time, anime, seleção...")
    raridade = models.CharField(max_length=10, choices=RARIDADES, default="comum")
    imagem = models.ImageField(upload_to="figurinhas/", blank=True)

    class Meta:
        ordering = ["colecao", "numero"]
        unique_together = [("colecao", "numero")]

    def __str__(self):
        return f"{self.colecao.emoji} {self.numero:02d} · {self.nome}"


class Posse(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posses")
    figurinha = models.ForeignKey(Figurinha, on_delete=models.CASCADE, related_name="posses")
    quantidade = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = [("usuario", "figurinha")]

    def __str__(self):
        return f"{self.usuario}: {self.figurinha} x{self.quantidade}"


class Pacote(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="pacotes")
    aberto_em = models.DateTimeField(auto_now_add=True)
    figurinhas = models.ManyToManyField(Figurinha)

    class Meta:
        ordering = ["-aberto_em"]

    def __str__(self):
        return f"Pacote de {self.usuario} em {self.aberto_em:%d/%m %H:%M}"


class Troca(models.Model):
    STATUS = [("pendente", "Pendente"), ("aceita", "Aceita"), ("recusada", "Recusada"), ("cancelada", "Cancelada")]
    ofertante = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="trocas_feitas")
    destinatario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                     related_name="trocas_recebidas", verbose_name="destinatário")
    oferece = models.ForeignKey(Figurinha, on_delete=models.CASCADE, related_name="+")
    pede = models.ForeignKey(Figurinha, on_delete=models.CASCADE, related_name="+")
    status = models.CharField(max_length=10, choices=STATUS, default="pendente")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.ofertante} oferece {self.oferece.nome} por {self.pede.nome} de {self.destinatario}"
