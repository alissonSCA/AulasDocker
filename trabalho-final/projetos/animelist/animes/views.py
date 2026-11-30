from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AnimeForm, ItemListaForm, ResenhaForm
from .models import Anime, Genero, ItemLista


def catalogo(request):
    animes = Anime.objects.prefetch_related("generos").annotate(
        media_nota=Avg("itens__nota"), fas=Count("itens", distinct=True)
    )
    q = request.GET.get("q", "").strip()
    genero = request.GET.get("genero", "")
    ordem = request.GET.get("ordem", "titulo")
    if q:
        animes = animes.filter(Q(titulo__icontains=q) | Q(titulo_original__icontains=q) | Q(estudio__icontains=q))
    if genero:
        animes = animes.filter(generos__id=genero)
    ordens = {"titulo": "titulo", "ano": "-ano", "nota": "-media_nota", "fas": "-fas"}
    animes = animes.order_by(ordens.get(ordem, "titulo"), "titulo")
    contexto = {
        "animes": animes,
        "generos": Genero.objects.all(),
        "q": q,
        "genero": genero,
        "ordem": ordem,
        "total_animes": Anime.objects.count(),
        "total_itens": ItemLista.objects.count(),
    }
    return render(request, "animes/catalogo.html", contexto)


def detalhe(request, pk):
    anime = get_object_or_404(Anime, pk=pk)
    item = None
    if request.user.is_authenticated:
        item = ItemLista.objects.filter(usuario=request.user, anime=anime).first()

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        if "salvar_lista" in request.POST:
            form_lista = ItemListaForm(request.POST, instance=item)
            if form_lista.is_valid():
                novo = form_lista.save(commit=False)
                novo.usuario, novo.anime = request.user, anime
                novo.episodios_vistos = min(novo.episodios_vistos, anime.episodios)
                novo.save()
                messages.success(request, f"{anime.titulo} salvo na sua lista!")
                return redirect("detalhe", pk=pk)
        elif "salvar_resenha" in request.POST:
            form_resenha = ResenhaForm(request.POST)
            if form_resenha.is_valid():
                r = form_resenha.save(commit=False)
                r.usuario, r.anime = request.user, anime
                r.save()
                messages.success(request, "Resenha publicada!")
                return redirect("detalhe", pk=pk)

    contexto = {
        "anime": anime,
        "media": anime.media(),
        "form_lista": ItemListaForm(instance=item),
        "form_resenha": ResenhaForm(),
        "item": item,
        "resenhas": anime.resenhas.select_related("usuario"),
        "contagem": [
            (rotulo, anime.itens.filter(status=chave).count()) for chave, rotulo in ItemLista.STATUS
        ],
    }
    return render(request, "animes/detalhe.html", contexto)


@login_required
def novo_anime(request):
    form = AnimeForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        anime = form.save(commit=False)
        anime.cadastrado_por = request.user
        anime.save()
        form.save_m2m()
        messages.success(request, f"{anime.titulo} cadastrado!")
        return redirect("detalhe", pk=anime.pk)
    return render(request, "animes/novo_anime.html", {"form": form})


@login_required
def minha_lista(request):
    itens = ItemLista.objects.filter(usuario=request.user).select_related("anime")
    grupos = [(rotulo, [i for i in itens if i.status == chave]) for chave, rotulo in ItemLista.STATUS]
    vistos = sum(i.episodios_vistos for i in itens)
    return render(request, "animes/minha_lista.html", {"grupos": grupos, "vistos": vistos, "total": len(itens)})


def ranking(request):
    melhores = (
        Anime.objects.annotate(media_nota=Avg("itens__nota"), votos=Count("itens__nota"))
        .filter(votos__gt=0)
        .order_by("-media_nota", "-votos")[:10]
    )
    populares = Anime.objects.annotate(fas=Count("itens")).filter(fas__gt=0).order_by("-fas", "titulo")[:10]
    return render(request, "animes/ranking.html", {"melhores": melhores, "populares": populares})
