"""Regras do jogo: invocação (gacha) e Torre dos desafios."""
import random

from django.db import transaction
from django.db.models import F

from .models import Copia, Invocacao, Personagem

CUSTO = 160            # moedas por invocação
CHANCE_5 = 0.016       # 1,6%
CHANCE_4 = 0.13        # 13%
PITY = 90              # a 90ª invocação sem 5★ garante um 5★
BONUS_DIARIO = 480


def sortear_estrelas(pity, sorte=random):
    if pity + 1 >= PITY:
        return 5
    r = sorte.random()
    if r < CHANCE_5:
        return 5
    if r < CHANCE_5 + CHANCE_4:
        return 4
    return 3


def invocar(jogador, vezes, sorte=random):
    """Faz `vezes` invocações. Devolve lista de (personagem, é_novo)."""
    custo = CUSTO * vezes
    if jogador.moedas < custo:
        raise ValueError(f"Moedas insuficientes: precisa de {custo}, você tem {jogador.moedas}.")
    por_estrela = {e: list(Personagem.objects.filter(estrelas=e)) for e in (3, 4, 5)}
    resultado = []
    with transaction.atomic():
        jogador.moedas -= custo
        for _ in range(vezes):
            estrelas = sortear_estrelas(jogador.pity, sorte)
            while not por_estrela[estrelas]:      # se não houver personagem dessa raridade, cai uma
                estrelas -= 1
            p = sorte.choice(por_estrela[estrelas])
            jogador.pity = 0 if estrelas == 5 else jogador.pity + 1
            copia, novo = Copia.objects.get_or_create(jogador=jogador, personagem=p)
            if not novo:
                Copia.objects.filter(pk=copia.pk).update(quantidade=F("quantidade") + 1)
            Invocacao.objects.create(jogador=jogador, personagem=p)
            resultado.append((p, novo))
        jogador.save()
    return resultado


def poder_inimigo(andar):
    return 350 + andar * 140


def recompensa(andar):
    return 100 + andar * 40


def desafiar_torre(jogador, sorte=random):
    """Tenta o próximo andar com a equipe atual. Devolve um dicionário com o relatório."""
    equipe = list(jogador.copias.filter(na_equipe=True).select_related("personagem"))
    if not equipe:
        raise ValueError("Monte uma equipe na sua coleção antes de subir a Torre.")
    andar = jogador.andar_maximo + 1
    elementos = {c.personagem.elemento for c in equipe}
    sinergia = 10 if len(elementos) >= 3 else 0          # equipe variada ganha +10%
    poder = sum(c.poder() for c in equipe) * (1 + sinergia / 100)
    rolagem = sorte.uniform(0.85, 1.15)
    poder_final = round(poder * rolagem)
    inimigo = poder_inimigo(andar)
    venceu = poder_final >= inimigo
    premio = 0
    if venceu:
        premio = recompensa(andar)
        jogador.andar_maximo = andar
        jogador.moedas += premio
        jogador.save()
    return {"andar": andar, "poder": poder_final, "inimigo": inimigo, "venceu": venceu, "premio": premio,
            "sinergia": sinergia, "sorte": round((rolagem - 1) * 100), "equipe": equipe}
