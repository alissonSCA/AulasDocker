from django.contrib import admin

from .models import Album, Artista, Genero, Musica, Show, Voto


class AlbumInline(admin.TabularInline):
    model = Album
    extra = 0


@admin.register(Artista)
class ArtistaAdmin(admin.ModelAdmin):
    list_display = ["nome", "genero", "origem"]
    list_filter = ["genero"]
    search_fields = ["nome"]
    inlines = [AlbumInline]


@admin.register(Musica)
class MusicaAdmin(admin.ModelAdmin):
    list_display = ["titulo", "artista", "album"]
    search_fields = ["titulo", "artista__nome"]


@admin.register(Voto)
class VotoAdmin(admin.ModelAdmin):
    list_display = ["usuario", "musica", "semana"]
    list_filter = ["semana"]


admin.site.register([Genero, Album, Show])
