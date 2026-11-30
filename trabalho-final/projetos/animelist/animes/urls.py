from django.urls import path

from . import views

urlpatterns = [
    path("", views.catalogo, name="catalogo"),
    path("anime/<int:pk>/", views.detalhe, name="detalhe"),
    path("anime/novo/", views.novo_anime, name="novo_anime"),
    path("minha-lista/", views.minha_lista, name="minha_lista"),
    path("ranking/", views.ranking, name="ranking"),
]
