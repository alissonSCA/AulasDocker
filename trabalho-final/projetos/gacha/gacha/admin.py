from django.contrib import admin

from .models import Copia, Invocacao, Jogador, Personagem


@admin.register(Personagem)
class PersonagemAdmin(admin.ModelAdmin):
    list_display = ["nome", "estrelas", "classe", "elemento", "ataque", "defesa", "hp"]
    list_filter = ["estrelas", "classe", "elemento"]


class CopiaInline(admin.TabularInline):
    model = Copia
    extra = 0


@admin.register(Jogador)
class JogadorAdmin(admin.ModelAdmin):
    list_display = ["usuario", "moedas", "pity", "andar_maximo"]
    inlines = [CopiaInline]


@admin.register(Invocacao)
class InvocacaoAdmin(admin.ModelAdmin):
    list_display = ["jogador", "personagem", "criado_em"]
    list_filter = ["personagem__estrelas"]
