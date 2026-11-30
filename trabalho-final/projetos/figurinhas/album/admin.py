from django.contrib import admin

from .models import Colecao, Figurinha, Pacote, Posse, Troca


@admin.register(Figurinha)
class FigurinhaAdmin(admin.ModelAdmin):
    list_display = ["numero", "nome", "grupo", "raridade", "colecao"]
    list_filter = ["colecao", "raridade"]
    search_fields = ["nome", "grupo"]


@admin.register(Posse)
class PosseAdmin(admin.ModelAdmin):
    list_display = ["usuario", "figurinha", "quantidade"]
    list_filter = ["usuario"]


@admin.register(Troca)
class TrocaAdmin(admin.ModelAdmin):
    list_display = ["ofertante", "destinatario", "oferece", "pede", "status", "criado_em"]
    list_filter = ["status"]


admin.site.register([Colecao, Pacote])
