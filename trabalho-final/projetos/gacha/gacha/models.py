from django.conf import settings
from django.db import models


class Personagem(models.Model):
    CLASSES = [("guerreiro", "Guerreiro(a)"), ("mago", "Mago(a)"), ("arqueiro", "Arqueiro(a)"),
               ("curandeiro", "Curandeiro(a)"), ("ladino", "Ladino(a)")]
    ELEMENTOS = [("fogo", "🔥 Fogo"), ("agua", "💧 Água"), ("vento", "🌪️ Vento"), ("terra", "🪨 Terra"),
                 ("luz", "☀️ Luz"), ("sombra", "🌑 Sombra")]
    ESTRELAS = [(3, "★★★"), (4, "★★★★"), (5, "★★★★★")]

    nome = models.CharField(max_length=60, unique=True)
    classe = models.CharField(max_length=12, choices=CLASSES)
    elemento = models.CharField(max_length=8, choices=ELEMENTOS)
    estrelas = models.PositiveSmallIntegerField(choices=ESTRELAS, default=3)
    ataque = models.PositiveIntegerField()
    defesa = models.PositiveIntegerField()
    hp = models.PositiveIntegerField("HP")
    descricao = models.TextField("descrição", blank=True)
    imagem = models.ImageField(upload_to="personagens/", blank=True)

    class Meta:
        ordering = ["-estrelas", "nome"]
        verbose_name_plural = "personagens"

    def __str__(self):
        return f"{self.nome} ({self.estrelas}★)"

    def poder_base(self):
        return self.ataque + self.defesa + self.hp // 2

    def emoji_elemento(self):
        return self.get_elemento_display().split()[0]

    def iniciais(self):
        palavras = self.nome.split()
        if len(palavras) == 1:
            return palavras[0][:2].upper()
        return "".join(p[0] for p in palavras[:2]).upper()


class Jogador(models.Model):
    MOEDAS_INICIAIS = 1600
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="jogador")
    moedas = models.PositiveIntegerField(default=MOEDAS_INICIAIS)
    pity = models.PositiveIntegerField(default=0, help_text="Invocações desde o último 5★")
    andar_maximo = models.PositiveIntegerField("andar máximo da Torre", default=0)
    ultimo_bonus = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "jogadores"

    def __str__(self):
        return str(self.usuario)

    @classmethod
    def de(cls, usuario):
        return cls.objects.get_or_create(usuario=usuario)[0]


class Copia(models.Model):
    """Um personagem na coleção do jogador. Cópias repetidas fortalecem (até +60%)."""
    LIMITE_EQUIPE = 4
    jogador = models.ForeignKey(Jogador, on_delete=models.CASCADE, related_name="copias")
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)
    na_equipe = models.BooleanField(default=False)
    obtido_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [("jogador", "personagem")]
        verbose_name = "cópia"

    def __str__(self):
        return f"{self.personagem} x{self.quantidade} ({self.jogador})"

    def bonus(self):
        return min(self.quantidade - 1, 6) * 10

    def poder(self):
        return round(self.personagem.poder_base() * (1 + self.bonus() / 100))


class Invocacao(models.Model):
    jogador = models.ForeignKey(Jogador, on_delete=models.CASCADE, related_name="invocacoes")
    personagem = models.ForeignKey(Personagem, on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em", "-id"]
        verbose_name = "invocação"
        verbose_name_plural = "invocações"

    def __str__(self):
        return f"{self.jogador} invocou {self.personagem}"
