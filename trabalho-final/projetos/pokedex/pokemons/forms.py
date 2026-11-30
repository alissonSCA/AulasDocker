from django import forms

from .models import MembroTime, Pokemon, Time


class TimeForm(forms.ModelForm):
    class Meta:
        model = Time
        fields = ["nome"]
        labels = {"nome": "Nome do time"}


class MembroForm(forms.ModelForm):
    class Meta:
        model = MembroTime
        fields = ["pokemon", "apelido"]


class PokemonForm(forms.ModelForm):
    class Meta:
        model = Pokemon
        fields = ["numero", "nome", "tipo1", "tipo2", "hp", "ataque", "defesa", "velocidade", "descricao", "imagem"]


class BatalhaForm(forms.Form):
    meu_time = forms.ModelChoiceField(queryset=Time.objects.none(), label="Meu time")
    adversario = forms.ModelChoiceField(queryset=Time.objects.none(), label="Adversário")

    def __init__(self, usuario, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["meu_time"].queryset = Time.objects.filter(treinador=usuario)
        self.fields["adversario"].queryset = Time.objects.exclude(treinador=usuario).select_related("treinador")
