from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("bonus/", views.bonus, name="bonus"),
    path("invocar/", views.invocar, name="invocar"),
    path("colecao/", views.colecao, name="colecao"),
    path("torre/", views.torre, name="torre"),
    path("personagens/", views.catalogo, name="catalogo"),
    path("personagens/novo/", views.novo_personagem, name="novo_personagem"),
    path("historico/", views.historico, name="historico"),
    path("ranking/", views.ranking, name="ranking"),
]
