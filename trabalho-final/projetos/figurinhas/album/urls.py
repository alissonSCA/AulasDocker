from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("album/<int:pk>/", views.ver_album, name="album"),
    path("pacote/", views.abrir_pacote, name="abrir_pacote"),
    path("repetidas/", views.repetidas, name="repetidas"),
    path("mercado/", views.mercado, name="mercado"),
    path("trocas/", views.trocas, name="trocas"),
    path("figurinha/nova/", views.nova_figurinha, name="nova_figurinha"),
    path("ranking/", views.ranking, name="ranking"),
]
