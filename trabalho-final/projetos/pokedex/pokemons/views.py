from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .batalha import simular
from .forms import BatalhaForm, MembroForm, PokemonForm, TimeForm
from .models import Batalha, MembroTime, Pokemon, Time, Tipo
from .tabela_tipos import NOMES, TIPOS, fraquezas_e_resistencias, multiplicador

CORES = dict(TIPOS)


def pokedex(request):
    pokemons = Pokemon.objects.select_related("tipo1", "tipo2")
    q = request.GET.get("q", "").strip()
    tipo = request.GET.get("tipo", "")
    ordem = request.GET.get("ordem", "numero")
    if q:
        filtro = Q(nome__icontains=q)
        if q.isdigit():
            filtro |= Q(numero=int(q))
        pokemons = pokemons.filter(filtro)
    if tipo:
        pokemons = pokemons.filter(Q(tipo1__id=tipo) | Q(tipo2__id=tipo))
    if ordem in ("ataque", "defesa", "hp", "velocidade"):
        pokemons = pokemons.order_by(f"-{ordem}", "numero")
    contexto = {"pokemons": pokemons, "tipos": Tipo.objects.all(), "q": q, "tipo": tipo, "ordem": ordem,
                "total": Pokemon.objects.count(), "times": Time.objects.count(), "batalhas": Batalha.objects.count()}
    return render(request, "pokemons/pokedex.html", contexto)


def detalhe(request, pk):
    p = get_object_or_404(Pokemon.objects.select_related("tipo1", "tipo2"), pk=pk)
    fracos, resiste, imune = fraquezas_e_resistencias(p.nomes_tipos())
    atributos = [("HP", p.hp), ("Ataque", p.ataque), ("Defesa", p.defesa), ("Velocidade", p.velocidade)]
    contexto = {
        "p": p,
        "atributos": [(n, v, min(100, round(v / 160 * 100))) for n, v in atributos],
        "fracos": [(t, m, CORES[t]) for t, m in fracos],
        "resiste": [(t, m, CORES[t]) for t, m in resiste],
        "imune": [(t, CORES[t]) for t in imune],
        "anterior": Pokemon.objects.filter(numero__lt=p.numero).order_by("-numero").first(),
        "proximo": Pokemon.objects.filter(numero__gt=p.numero).order_by("numero").first(),
    }
    return render(request, "pokemons/detalhe.html", contexto)


@login_required
def novo_pokemon(request):
    form = PokemonForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        p = form.save()
        messages.success(request, f"{p.nome} entrou na Pokédex!")
        return redirect("detalhe", pk=p.pk)
    return render(request, "pokemons/form.html", {"form": form, "titulo": "Novo pokémon", "upload": True})


def tabela(request):
    linhas = []
    for atk in NOMES:
        celulas = []
        for d in NOMES:
            m = multiplicador(atk, [d])
            celulas.append({1: "", 2: "2", 0.5: "½", 0: "0"}[m])
        linhas.append((atk, CORES[atk], celulas))
    return render(request, "pokemons/tabela.html", {"linhas": linhas, "tipos": TIPOS})


@login_required
def meus_times(request):
    form = TimeForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        t = form.save(commit=False)
        t.treinador = request.user
        t.save()
        messages.success(request, f"Time {t.nome} criado. Agora escolha os pokémons!")
        return redirect("time", pk=t.pk)
    times = Time.objects.filter(treinador=request.user).prefetch_related("membros__pokemon")
    return render(request, "pokemons/meus_times.html", {"times": times, "form": form})


def ver_time(request, pk):
    time = get_object_or_404(Time, pk=pk)
    dono = request.user == time.treinador
    form = MembroForm(request.POST or None)
    if request.method == "POST" and dono:
        if "remover" in request.POST:
            MembroTime.objects.filter(time=time, pk=request.POST["remover"]).delete()
            messages.info(request, "Pokémon removido do time.")
            return redirect("time", pk=pk)
        if time.membros.count() >= MembroTime.LIMITE:
            messages.error(request, f"Um time pode ter no máximo {MembroTime.LIMITE} pokémons.")
        elif form.is_valid():
            m = form.save(commit=False)
            m.time, m.ordem = time, time.membros.count() + 1
            m.save()
            messages.success(request, f"{m.pokemon.nome} entrou no time!")
            return redirect("time", pk=pk)
    batalhas = Batalha.objects.filter(Q(time_a=time) | Q(time_b=time)).select_related("time_a", "time_b", "vencedor")[:10]
    return render(request, "pokemons/time.html", {"time": time, "dono": dono, "form": form,
                                                   "membros": time.membros_ordenados(), "batalhas": batalhas,
                                                   "limite": MembroTime.LIMITE})


@login_required
def batalhar(request):
    form = BatalhaForm(request.user, request.POST or None)
    if request.method == "POST" and form.is_valid():
        a, b = form.cleaned_data["meu_time"], form.cleaned_data["adversario"]
        try:
            vencedor, pa, pb, relatorio = simular(a, b)
        except ValueError as erro:
            messages.error(request, str(erro))
        else:
            batalha = Batalha.objects.create(time_a=a, time_b=b, vencedor=vencedor, pontos_a=pa, pontos_b=pb,
                                             relatorio=relatorio)
            perdedor = b if vencedor == a else a
            vencedor.vitorias += 1
            perdedor.derrotas += 1
            vencedor.save()
            perdedor.save()
            return redirect("resultado", pk=batalha.pk)
    return render(request, "pokemons/batalhar.html", {"form": form})


def resultado(request, pk):
    b = get_object_or_404(Batalha.objects.select_related("time_a", "time_b", "vencedor"), pk=pk)
    return render(request, "pokemons/resultado.html", {"b": b, "linhas": b.relatorio.splitlines()})


def ranking(request):
    times = Time.objects.select_related("treinador").filter(Q(vitorias__gt=0) | Q(derrotas__gt=0))[:15]
    recentes = Batalha.objects.select_related("time_a", "time_b", "vencedor")[:10]
    return render(request, "pokemons/ranking.html", {"times": times, "recentes": recentes})
