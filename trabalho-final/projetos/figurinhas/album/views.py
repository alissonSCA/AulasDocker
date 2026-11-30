import random

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Count, F, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import FigurinhaForm
from .models import Colecao, Figurinha, Pacote, Posse, Troca

PACOTES_POR_DIA = 3
FIGURINHAS_POR_PACOTE = 5


def ganhar(usuario, figurinha, qtd=1):
    posse, criada = Posse.objects.get_or_create(usuario=usuario, figurinha=figurinha, defaults={"quantidade": qtd})
    if not criada:
        Posse.objects.filter(pk=posse.pk).update(quantidade=F("quantidade") + qtd)


def perder(usuario, figurinha):
    posse = Posse.objects.get(usuario=usuario, figurinha=figurinha)
    if posse.quantidade > 1:
        posse.quantidade -= 1
        posse.save()
    else:
        posse.delete()


def pacotes_hoje(usuario):
    inicio = timezone.localtime().replace(hour=0, minute=0, second=0, microsecond=0)
    return Pacote.objects.filter(usuario=usuario, aberto_em__gte=inicio).count()


def inicio(request):
    colecoes = Colecao.objects.annotate(total=Count("figurinhas"))
    progresso = []
    for c in colecoes:
        tenho = 0
        if request.user.is_authenticated:
            tenho = Posse.objects.filter(usuario=request.user, figurinha__colecao=c).count()
        progresso.append((c, tenho, round(tenho * 100 / c.total) if c.total else 0))
    contexto = {"progresso": progresso, "restantes": None,
                "trocas_pendentes": 0, "total_trocas": Troca.objects.filter(status="aceita").count()}
    if request.user.is_authenticated:
        contexto["restantes"] = PACOTES_POR_DIA - pacotes_hoje(request.user)
        contexto["trocas_pendentes"] = Troca.objects.filter(destinatario=request.user, status="pendente").count()
    return render(request, "album/inicio.html", contexto)


def ver_album(request, pk):
    colecao = get_object_or_404(Colecao, pk=pk)
    minhas = {}
    if request.user.is_authenticated:
        minhas = dict(Posse.objects.filter(usuario=request.user, figurinha__colecao=colecao)
                      .values_list("figurinha_id", "quantidade"))
    figs = [(f, minhas.get(f.id, 0)) for f in colecao.figurinhas.all()]
    tenho = sum(1 for _, q in figs if q)
    return render(request, "album/album.html", {"colecao": colecao, "figs": figs, "tenho": tenho,
                                                "pct": round(tenho * 100 / len(figs)) if figs else 0})


@login_required
def abrir_pacote(request):
    if request.method != "POST":
        return redirect("inicio")
    if pacotes_hoje(request.user) >= PACOTES_POR_DIA:
        messages.error(request, f"Você já abriu os {PACOTES_POR_DIA} pacotinhos de hoje. Volte amanhã!")
        return redirect("inicio")
    todas = list(Figurinha.objects.select_related("colecao"))
    if not todas:
        messages.error(request, "Ainda não há figurinhas cadastradas.")
        return redirect("inicio")
    pesos = [Figurinha.PESO[f.raridade] for f in todas]
    sorteadas = random.choices(todas, weights=pesos, k=FIGURINHAS_POR_PACOTE)
    ja_tinha = set(Posse.objects.filter(usuario=request.user).values_list("figurinha_id", flat=True))
    with transaction.atomic():
        pacote = Pacote.objects.create(usuario=request.user)
        pacote.figurinhas.set(sorteadas)
        resultado = []
        for f in sorteadas:
            resultado.append((f, f.id not in ja_tinha))
            ja_tinha.add(f.id)
            ganhar(request.user, f)
    return render(request, "album/pacote.html", {"resultado": resultado,
                                                 "restantes": PACOTES_POR_DIA - pacotes_hoje(request.user)})


@login_required
def repetidas(request):
    minhas = Posse.objects.filter(usuario=request.user, quantidade__gt=1).select_related("figurinha__colecao")
    return render(request, "album/repetidas.html", {"minhas": minhas})


@login_required
def mercado(request):
    """Repetidas dos outros que eu ainda não tenho."""
    tenho = Posse.objects.filter(usuario=request.user).values_list("figurinha_id", flat=True)
    ofertas = (Posse.objects.filter(quantidade__gt=1).exclude(usuario=request.user).exclude(figurinha_id__in=tenho)
               .select_related("usuario", "figurinha__colecao").order_by("figurinha__colecao", "figurinha__numero"))
    minhas_repetidas = Posse.objects.filter(usuario=request.user, quantidade__gt=1).select_related("figurinha")
    if request.method == "POST":
        destino = get_object_or_404(get_user_model(), pk=request.POST.get("destinatario"))
        pede = get_object_or_404(Figurinha, pk=request.POST.get("pede"))
        oferece = get_object_or_404(Figurinha, pk=request.POST.get("oferece"))
        if not minhas_repetidas.filter(figurinha=oferece).exists():
            messages.error(request, "Você só pode oferecer figurinhas repetidas.")
        else:
            Troca.objects.create(ofertante=request.user, destinatario=destino, oferece=oferece, pede=pede)
            messages.success(request, f"Proposta enviada para {destino.username}!")
        return redirect("trocas")
    return render(request, "album/mercado.html", {"ofertas": ofertas, "minhas_repetidas": minhas_repetidas})


@login_required
def trocas(request):
    if request.method == "POST":
        t = get_object_or_404(Troca, pk=request.POST.get("troca"), status="pendente")
        acao = request.POST.get("acao")
        if acao == "cancelar" and t.ofertante == request.user:
            t.status = "cancelada"
            t.save()
        elif acao == "recusar" and t.destinatario == request.user:
            t.status = "recusada"
            t.save()
        elif acao == "aceitar" and t.destinatario == request.user:
            ok_ofertante = Posse.objects.filter(usuario=t.ofertante, figurinha=t.oferece, quantidade__gt=1).exists()
            ok_destino = Posse.objects.filter(usuario=t.destinatario, figurinha=t.pede, quantidade__gt=1).exists()
            if not (ok_ofertante and ok_destino):
                messages.error(request, "Essa troca não é mais possível: alguém não tem mais a repetida.")
                t.status = "cancelada"
                t.save()
            else:
                with transaction.atomic():
                    perder(t.ofertante, t.oferece)
                    perder(t.destinatario, t.pede)
                    ganhar(t.destinatario, t.oferece)
                    ganhar(t.ofertante, t.pede)
                    t.status = "aceita"
                    t.save()
                messages.success(request, f"Troca feita! Você ganhou {t.oferece.nome}.")
        return redirect("trocas")
    recebidas = Troca.objects.filter(destinatario=request.user).select_related("ofertante", "oferece", "pede")
    feitas = Troca.objects.filter(ofertante=request.user).select_related("destinatario", "oferece", "pede")
    return render(request, "album/trocas.html", {"recebidas": recebidas[:30], "feitas": feitas[:30]})


@login_required
def nova_figurinha(request):
    form = FigurinhaForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        f = form.save()
        messages.success(request, f"Figurinha {f} criada!")
        return redirect("album", pk=f.colecao_id)
    return render(request, "album/form.html", {"form": form, "titulo": "Nova figurinha"})


def ranking(request):
    total = Figurinha.objects.count() or 1
    usuarios = (get_user_model().objects.annotate(diferentes=Count("posses"), total_figs=Sum("posses__quantidade"))
                .filter(diferentes__gt=0).order_by("-diferentes", "-total_figs")[:15])
    linhas = [(u, u.diferentes, u.total_figs, round(u.diferentes * 100 / total)) for u in usuarios]
    return render(request, "album/ranking.html", {"linhas": linhas})
