"""Simulação simples de batalha entre dois times.

Os pokémons se enfrentam em duelos (1º contra 1º, 2º contra 2º...).
Em cada duelo, o poder de cada lado é:
    ataque x melhor multiplicador de tipo  +  metade da defesa  +  metade do HP  +  30% da velocidade
com uma pitada de sorte (de 90% a 110%). Quem vence mais duelos vence a batalha.
"""
import random

from .tabela_tipos import melhor_ataque


def poder(atacante, defensor, sorte):
    mult, tipo = melhor_ataque(atacante.nomes_tipos(), defensor.nomes_tipos())
    base = atacante.ataque * mult + atacante.defesa * 0.5 + atacante.hp * 0.5 + atacante.velocidade * 0.3
    return base * sorte.uniform(0.9, 1.1), mult, tipo


def simular(time_a, time_b, semente=None):
    sorte = random.Random(semente)
    a = [m.pokemon for m in time_a.membros_ordenados()]
    b = [m.pokemon for m in time_b.membros_ordenados()]
    if not a or not b:
        raise ValueError("Os dois times precisam ter pelo menos um pokémon.")
    duelos = max(len(a), len(b))
    pontos_a = pontos_b = 0
    total_a = total_b = 0.0
    linhas = []
    for i in range(duelos):
        pa, pb = a[i % len(a)], b[i % len(b)]
        poder_a, mult_a, tipo_a = poder(pa, pb, sorte)
        poder_b, mult_b, tipo_b = poder(pb, pa, sorte)
        total_a += poder_a
        total_b += poder_b
        if poder_a >= poder_b:
            pontos_a += 1
            vencedor = pa.nome
        else:
            pontos_b += 1
            vencedor = pb.nome
        linhas.append(
            f"Duelo {i + 1}: {pa.nome} ({tipo_a} {mult_a:g}x, {poder_a:.0f}) x "
            f"{pb.nome} ({tipo_b} {mult_b:g}x, {poder_b:.0f}) -> vence {vencedor}"
        )
    if pontos_a == pontos_b:
        vencedor_time = time_a if total_a >= total_b else time_b
        linhas.append(f"Empate em duelos! Desempate pelo poder total: {total_a:.0f} x {total_b:.0f}")
    else:
        vencedor_time = time_a if pontos_a > pontos_b else time_b
    return vencedor_time, pontos_a, pontos_b, "\n".join(linhas)
