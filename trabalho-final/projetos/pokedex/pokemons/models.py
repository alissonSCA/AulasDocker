from django.conf import settings
from django.db import models


class Tipo(models.Model):
    nome = models.CharField(max_length=20, unique=True)
    cor = models.CharField(max_length=7, default="#888888")

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Pokemon(models.Model):
    numero = models.PositiveIntegerField("número", unique=True)
    nome = models.CharField(max_length=40, unique=True)
    tipo1 = models.ForeignKey(Tipo, on_delete=models.PROTECT, related_name="+", verbose_name="tipo principal")
    tipo2 = models.ForeignKey(Tipo, on_delete=models.PROTECT, related_name="+", null=True, blank=True,
                              verbose_name="tipo secundário")
    hp = models.PositiveIntegerField("HP")
    ataque = models.PositiveIntegerField()
    defesa = models.PositiveIntegerField()
    velocidade = models.PositiveIntegerField()
    descricao = models.TextField("descrição", blank=True)
    imagem = models.ImageField(upload_to="pokemons/", blank=True,
                               help_text="Opcional. Pode ser um desenho da equipe!")

    class Meta:
        ordering = ["numero"]
        verbose_name = "pokémon"

    def __str__(self):
        return f"#{self.numero:03d} {self.nome}"

    def tipos(self):
        return [t for t in (self.tipo1, self.tipo2) if t]

    def nomes_tipos(self):
        return [t.nome for t in self.tipos()]

    def total(self):
        return self.hp + self.ataque + self.defesa + self.velocidade


class Time(models.Model):
    nome = models.CharField(max_length=60)
    treinador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="times")
    vitorias = models.PositiveIntegerField("vitórias", default=0)
    derrotas = models.PositiveIntegerField(default=0)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-vitorias", "nome"]

    def __str__(self):
        return f"{self.nome} ({self.treinador})"

    def membros_ordenados(self):
        return self.membros.select_related("pokemon__tipo1", "pokemon__tipo2").order_by("ordem", "id")


class MembroTime(models.Model):
    LIMITE = 6
    time = models.ForeignKey(Time, on_delete=models.CASCADE, related_name="membros")
    pokemon = models.ForeignKey(Pokemon, on_delete=models.CASCADE)
    apelido = models.CharField(max_length=30, blank=True)
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "membro do time"
        verbose_name_plural = "membros do time"

    def __str__(self):
        return self.apelido or self.pokemon.nome


class Batalha(models.Model):
    time_a = models.ForeignKey(Time, on_delete=models.CASCADE, related_name="batalhas_como_a")
    time_b = models.ForeignKey(Time, on_delete=models.CASCADE, related_name="batalhas_como_b")
    vencedor = models.ForeignKey(Time, on_delete=models.SET_NULL, null=True, related_name="+")
    pontos_a = models.PositiveSmallIntegerField(default=0)
    pontos_b = models.PositiveSmallIntegerField(default=0)
    relatorio = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.time_a.nome} x {self.time_b.nome}"
