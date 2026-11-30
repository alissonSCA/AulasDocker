from django import forms

from .models import Anime, ItemLista, Resenha


class AnimeForm(forms.ModelForm):
    class Meta:
        model = Anime
        fields = ["titulo", "titulo_original", "ano", "estudio", "episodios", "exibicao", "generos", "sinopse", "capa"]
        widgets = {"generos": forms.CheckboxSelectMultiple}


class ItemListaForm(forms.ModelForm):
    class Meta:
        model = ItemLista
        fields = ["status", "episodios_vistos", "nota"]


class ResenhaForm(forms.ModelForm):
    class Meta:
        model = Resenha
        fields = ["texto"]
        widgets = {"texto": forms.Textarea(attrs={"placeholder": "O que você achou? Sem spoilers, por favor!"})}
        labels = {"texto": "Sua resenha"}
