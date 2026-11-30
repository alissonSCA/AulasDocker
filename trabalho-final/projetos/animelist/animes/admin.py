from django.contrib import admin

from .models import Anime, Genero, ItemLista, Resenha


@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = ["titulo", "ano", "estudio", "episodios", "exibicao"]
    list_filter = ["exibicao", "generos"]
    search_fields = ["titulo", "titulo_original", "estudio"]
    filter_horizontal = ["generos"]


admin.site.register(Genero)


@admin.register(ItemLista)
class ItemListaAdmin(admin.ModelAdmin):
    list_display = ["usuario", "anime", "status", "episodios_vistos", "nota"]
    list_filter = ["status"]


@admin.register(Resenha)
class ResenhaAdmin(admin.ModelAdmin):
    list_display = ["usuario", "anime", "criado_em"]
