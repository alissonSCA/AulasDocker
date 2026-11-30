from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("artista/<int:pk>/", views.artista, name="artista"),
    path("artista/novo/", views.novo_artista, name="novo_artista"),
    path("album/novo/", views.novo_album, name="novo_album"),
    path("musica/nova/", views.nova_musica, name="nova_musica"),
    path("votar/", views.votar, name="votar"),
    path("agenda/", views.agenda, name="agenda"),
    path("agenda/novo/", views.novo_show, name="novo_show"),
    path("ranking/", views.ranking, name="ranking"),
]
