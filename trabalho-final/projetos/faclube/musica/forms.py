from django import forms

from .models import Album, Artista, Musica, Show


class ArtistaForm(forms.ModelForm):
    class Meta:
        model = Artista
        fields = ["nome", "genero", "origem", "bio", "foto"]


class AlbumForm(forms.ModelForm):
    class Meta:
        model = Album
        fields = ["artista", "titulo", "ano", "capa"]


class MusicaForm(forms.ModelForm):
    class Meta:
        model = Musica
        fields = ["artista", "album", "titulo"]


class ShowForm(forms.ModelForm):
    class Meta:
        model = Show
        fields = ["artista", "cidade", "local", "data"]
        widgets = {"data": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M")}
