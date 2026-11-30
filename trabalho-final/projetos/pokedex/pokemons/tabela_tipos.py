"""Tabela de efetividade entre tipos (ataque -> defesa).

Só aparecem os casos diferentes de 1x:
2 = super efetivo, 0.5 = pouco efetivo, 0 = não afeta.
"""

TIPOS = [
    ("Normal", "#a8a77a"), ("Fogo", "#ee8130"), ("Água", "#6390f0"), ("Elétrico", "#e6bc2f"),
    ("Planta", "#7ac74c"), ("Gelo", "#76cfcf"), ("Lutador", "#c22e28"), ("Venenoso", "#a33ea1"),
    ("Terrestre", "#d2b05a"), ("Voador", "#a98ff3"), ("Psíquico", "#f95587"), ("Inseto", "#a6b91a"),
    ("Pedra", "#b6a136"), ("Fantasma", "#735797"), ("Dragão", "#6f35fc"), ("Sombrio", "#705746"),
    ("Metálico", "#9ea6b8"), ("Fada", "#d685ad"),
]

EFETIVIDADE = {
    "Normal": {"Pedra": .5, "Metálico": .5, "Fantasma": 0},
    "Fogo": {"Fogo": .5, "Água": .5, "Planta": 2, "Gelo": 2, "Inseto": 2, "Pedra": .5, "Dragão": .5, "Metálico": 2},
    "Água": {"Fogo": 2, "Água": .5, "Planta": .5, "Terrestre": 2, "Pedra": 2, "Dragão": .5},
    "Elétrico": {"Água": 2, "Elétrico": .5, "Planta": .5, "Terrestre": 0, "Voador": 2, "Dragão": .5},
    "Planta": {"Fogo": .5, "Água": 2, "Planta": .5, "Venenoso": .5, "Terrestre": 2, "Voador": .5, "Inseto": .5,
               "Pedra": 2, "Dragão": .5, "Metálico": .5},
    "Gelo": {"Fogo": .5, "Água": .5, "Planta": 2, "Gelo": .5, "Terrestre": 2, "Voador": 2, "Dragão": 2, "Metálico": .5},
    "Lutador": {"Normal": 2, "Gelo": 2, "Venenoso": .5, "Voador": .5, "Psíquico": .5, "Inseto": .5, "Pedra": 2,
                "Fantasma": 0, "Sombrio": 2, "Metálico": 2, "Fada": .5},
    "Venenoso": {"Planta": 2, "Venenoso": .5, "Terrestre": .5, "Pedra": .5, "Fantasma": .5, "Metálico": 0, "Fada": 2},
    "Terrestre": {"Fogo": 2, "Elétrico": 2, "Planta": .5, "Venenoso": 2, "Voador": 0, "Inseto": .5, "Pedra": 2,
                  "Metálico": 2},
    "Voador": {"Elétrico": .5, "Planta": 2, "Lutador": 2, "Inseto": 2, "Pedra": .5, "Metálico": .5},
    "Psíquico": {"Lutador": 2, "Venenoso": 2, "Psíquico": .5, "Sombrio": 0, "Metálico": .5},
    "Inseto": {"Fogo": .5, "Planta": 2, "Lutador": .5, "Venenoso": .5, "Voador": .5, "Psíquico": 2, "Fantasma": .5,
               "Sombrio": 2, "Metálico": .5, "Fada": .5},
    "Pedra": {"Fogo": 2, "Gelo": 2, "Lutador": .5, "Terrestre": .5, "Voador": 2, "Inseto": 2, "Metálico": .5},
    "Fantasma": {"Normal": 0, "Psíquico": 2, "Fantasma": 2, "Sombrio": .5},
    "Dragão": {"Dragão": 2, "Metálico": .5, "Fada": 0},
    "Sombrio": {"Lutador": .5, "Psíquico": 2, "Fantasma": 2, "Sombrio": .5, "Fada": .5},
    "Metálico": {"Fogo": .5, "Água": .5, "Elétrico": .5, "Gelo": 2, "Pedra": 2, "Metálico": .5, "Fada": 2},
    "Fada": {"Fogo": .5, "Lutador": 2, "Venenoso": .5, "Dragão": 2, "Sombrio": 2, "Metálico": .5},
}

NOMES = [n for n, _ in TIPOS]


def multiplicador(ataque, defesas):
    """Multiplicador de um tipo de ataque contra um ou dois tipos de defesa."""
    m = 1.0
    for d in defesas:
        m *= EFETIVIDADE.get(ataque, {}).get(d, 1)
    return m


def melhor_ataque(tipos_atacante, tipos_defensor):
    """O atacante usa o melhor dos seus tipos. Devolve (multiplicador, tipo usado)."""
    return max((multiplicador(t, tipos_defensor), t) for t in tipos_atacante)


def fraquezas_e_resistencias(tipos_defensor):
    fracos, resiste, imune = [], [], []
    for atk in NOMES:
        m = multiplicador(atk, tipos_defensor)
        if m == 0:
            imune.append(atk)
        elif m > 1:
            fracos.append((atk, m))
        elif m < 1:
            resiste.append((atk, m))
    return fracos, resiste, imune
