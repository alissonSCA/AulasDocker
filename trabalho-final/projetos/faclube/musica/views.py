from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import AlbumForm, ArtistaForm, MusicaForm, ShowForm
from .models import Artista, Genero, Musica, Show, Voto, semana_atual


def top_da_semana(limite=10):
    return (Musica.objects.filter(votos__semana=semana_atual()).select_related("artista")
            .annotate(n=Count("votos")).order_by("-n", "titulo")[:limite])


def inicio(request):
    artistas = Artista.objects.select_related("genero").annotate(fas=Count("seguidores", distinct=True))
    q = request.GET.get("q", "").strip()
    genero = request.GET.get("genero", "")
    if q:
        artistas = artistas.filter(Q(nome__icontains=q) | Q(origem__icontains=q))
    if genero:
        artistas = artistas.filter(genero__id=genero)
    contexto = {
        "artistas": artistas.order_by("-fas", "nome"),
        "generos": Genero.objects.all(),
        "q": q,
        "genero": genero,
        "top": top_da_semana(5),
        "semana": semana_atual(),
        "proximos": Show.objects.filter(data__gte=timezone.now()).select_related("artista")[:3],
    }
    return render(request, "musica/inicio.html", contexto)


def artista(request, pk):
    a = get_object_or_404(Artista.objects.select_related("genero"), pk=pk)
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        if a.seguidores.filter(pk=request.user.pk).exists():
            a.seguidores.remove(request.user)
            messages.info(request, f"Você deixou de seguir {a.nome}.")
        else:
            a.seguidores.add(request.user)
            messages.success(request, f"Agora você segue {a.nome}!")
        return redirect("artista", pk=pk)
    contexto = {
        "a": a,
        "segue": request.user.is_authenticated and a.seguidores.filter(pk=request.user.pk).exists(),
        "albuns": a.albuns.prefetch_related("musicas"),
        "singles": a.musicas.filter(album=None),
        "shows": a.shows.filter(data__gte=timezone.now()),
        "fas": a.seguidores.count(),
    }
    return render(request, "musica/artista.html", contexto)


@login_required
def votar(request):
    semana = semana_atual()
    meu = Voto.objects.filter(usuario=request.user, semana=semana).select_related("musica__artista").first()
    if request.method == "POST":
        musica = get_object_or_404(Musica, pk=request.POST.get("musica"))
        Voto.objects.update_or_create(usuario=request.user, semana=semana, defaults={"musica": musica})
        messages.success(request, f"Voto registrado em “{musica.titulo}”! Você pode mudar até o fim da semana.")
        return redirect("votar")
    q = request.GET.get("q", "").strip()
    musicas = Musica.objects.select_related("artista", "album")
    if q:
        musicas = musicas.filter(Q(titulo__icontains=q) | Q(artista__nome__icontains=q))
    return render(request, "musica/votar.html", {"musicas": musicas.order_by("artista__nome", "titulo"), "meu": meu,
                                                 "top": top_da_semana(), "semana": semana, "q": q})


def agenda(request):
    shows = Show.objects.filter(data__gte=timezone.now()).select_related("artista")
    return render(request, "musica/agenda.html", {"shows": shows})


def _form(request, form_cls, titulo, destino, upload=False, extra=None):
    form = form_cls(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        if extra:
            extra(obj)
        obj.save()
        form.save_m2m()
        messages.success(request, f"{obj} cadastrado!")
        return redirect(destino(obj))
    return render(request, "musica/form.html", {"form": form, "titulo": titulo, "upload": upload})


@login_required
def novo_artista(request):
    return _form(request, ArtistaForm, "Novo artista", lambda o: f"/artista/{o.pk}/", upload=True)


@login_required
def novo_album(request):
    return _form(request, AlbumForm, "Novo álbum", lambda o: f"/artista/{o.artista_id}/", upload=True)


@login_required
def nova_musica(request):
    return _form(request, MusicaForm, "Nova música", lambda o: f"/artista/{o.artista_id}/")


@login_required
def novo_show(request):
    def dono(obj):
        obj.cadastrado_por = request.user
    return _form(request, ShowForm, "Novo show", lambda o: "/agenda/", extra=dono)


def ranking(request):
    artistas = Artista.objects.annotate(fas=Count("seguidores")).order_by("-fas", "nome")[:10]
    historico = (Voto.objects.values("semana", "musica__titulo", "musica__artista__nome")
                 .annotate(n=Count("id")).order_by("-semana", "-n"))
    campeas, vistas = [], set()
    for v in historico:
        if v["semana"] not in vistas:
            vistas.add(v["semana"])
            campeas.append(v)
    return render(request, "musica/ranking.html", {"artistas": artistas, "campeas": campeas[:8]})
