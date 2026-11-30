from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from . import regras
from .forms import PersonagemForm
from .models import Copia, Invocacao, Jogador, Personagem


def inicio(request):
    contexto = {"total": Personagem.objects.count(), "ultimos5": Invocacao.objects.filter(personagem__estrelas=5)
                .select_related("jogador__usuario", "personagem")[:5], "regras": regras}
    if request.user.is_authenticated:
        j = Jogador.de(request.user)
        contexto.update(j=j, bonus_disponivel=j.ultimo_bonus != timezone.localdate(),
                        faltam_pity=regras.PITY - j.pity, colecao=j.copias.count())
    return render(request, "gacha/inicio.html", contexto)


@login_required
def bonus(request):
    if request.method == "POST":
        j = Jogador.de(request.user)
        hoje = timezone.localdate()
        if j.ultimo_bonus == hoje:
            messages.error(request, "Você já pegou o bônus de hoje.")
        else:
            j.moedas += regras.BONUS_DIARIO
            j.ultimo_bonus = hoje
            j.save()
            messages.success(request, f"+{regras.BONUS_DIARIO} moedas! Volte amanhã para mais.")
    return redirect("inicio")


@login_required
def invocar(request):
    if request.method != "POST":
        return redirect("inicio")
    vezes = 10 if request.POST.get("vezes") == "10" else 1
    j = Jogador.de(request.user)
    try:
        resultado = regras.invocar(j, vezes)
    except ValueError as erro:
        messages.error(request, str(erro))
        return redirect("inicio")
    melhor = max(p.estrelas for p, _ in resultado)
    return render(request, "gacha/resultado.html", {"resultado": resultado, "j": j, "melhor": melhor})


@login_required
def colecao(request):
    j = Jogador.de(request.user)
    if request.method == "POST":
        c = get_object_or_404(Copia, pk=request.POST.get("copia"), jogador=j)
        if c.na_equipe:
            c.na_equipe = False
            c.save()
        elif j.copias.filter(na_equipe=True).count() >= Copia.LIMITE_EQUIPE:
            messages.error(request, f"A equipe tem no máximo {Copia.LIMITE_EQUIPE} personagens.")
        else:
            c.na_equipe = True
            c.save()
        return redirect("colecao")
    copias = j.copias.select_related("personagem").order_by("-na_equipe", "-personagem__estrelas", "personagem__nome")
    equipe = [c for c in copias if c.na_equipe]
    return render(request, "gacha/colecao.html", {"j": j, "copias": copias, "equipe": equipe,
                                                  "poder": sum(c.poder() for c in equipe),
                                                  "total": Personagem.objects.count(), "limite": Copia.LIMITE_EQUIPE})


@login_required
def torre(request):
    j = Jogador.de(request.user)
    relatorio = None
    if request.method == "POST":
        try:
            relatorio = regras.desafiar_torre(j)
        except ValueError as erro:
            messages.error(request, str(erro))
            return redirect("colecao")
    andares = [(n, regras.poder_inimigo(n), regras.recompensa(n), n <= j.andar_maximo)
               for n in range(max(1, j.andar_maximo - 2), j.andar_maximo + 4)]
    equipe = j.copias.filter(na_equipe=True).select_related("personagem")
    return render(request, "gacha/torre.html", {"j": j, "r": relatorio, "andares": reversed(andares),
                                                "poder": sum(c.poder() for c in equipe)})


def catalogo(request):
    por_estrela = [(e, Personagem.objects.filter(estrelas=e)) for e in (5, 4, 3)]
    return render(request, "gacha/catalogo.html", {"por_estrela": por_estrela, "regras": regras,
                                                   "chance5": regras.CHANCE_5 * 100, "chance4": regras.CHANCE_4 * 100})


@login_required
def historico(request):
    j = Jogador.de(request.user)
    return render(request, "gacha/historico.html",
                  {"invocacoes": j.invocacoes.select_related("personagem")[:60], "j": j})


@login_required
def novo_personagem(request):
    form = PersonagemForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        p = form.save()
        messages.success(request, f"{p.nome} agora pode ser invocado!")
        return redirect("catalogo")
    return render(request, "gacha/form.html", {"form": form, "titulo": "Criar personagem"})


def ranking(request):
    jogadores = (Jogador.objects.select_related("usuario").annotate(n=Count("copias"))
                 .order_by("-andar_maximo", "-n")[:15])
    return render(request, "gacha/ranking.html", {"jogadores": jogadores})
