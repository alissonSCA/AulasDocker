from django.urls import path

from . import views

urlpatterns = [
    path("", views.pokedex, name="pokedex"),
    path("pokemon/<int:pk>/", views.detalhe, name="detalhe"),
    path("pokemon/novo/", views.novo_pokemon, name="novo_pokemon"),
    path("tipos/", views.tabela, name="tabela"),
    path("times/", views.meus_times, name="meus_times"),
    path("times/<int:pk>/", views.ver_time, name="time"),
    path("batalha/", views.batalhar, name="batalhar"),
    path("batalha/<int:pk>/", views.resultado, name="resultado"),
    path("ranking/", views.ranking, name="ranking"),
]
