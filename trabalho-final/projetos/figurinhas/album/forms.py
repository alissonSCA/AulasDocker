from django import forms

from .models import Figurinha


class FigurinhaForm(forms.ModelForm):
    class Meta:
        model = Figurinha
        fields = ["colecao", "numero", "nome", "grupo", "raridade", "imagem"]
