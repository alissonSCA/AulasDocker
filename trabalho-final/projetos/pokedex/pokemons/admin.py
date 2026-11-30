from django.contrib import admin

from .models import Batalha, MembroTime, Pokemon, Time, Tipo


@admin.register(Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    list_display = ["numero", "nome", "tipo1", "tipo2", "hp", "ataque", "defesa", "velocidade"]
    list_filter = ["tipo1"]
    search_fields = ["nome"]


class MembroInline(admin.TabularInline):
    model = MembroTime
    extra = 0


@admin.register(Time)
class TimeAdmin(admin.ModelAdmin):
    list_display = ["nome", "treinador", "vitorias", "derrotas"]
    inlines = [MembroInline]


admin.site.register(Tipo)
admin.site.register(Batalha)
