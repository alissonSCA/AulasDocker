from django import forms

from .models import Personagem


class PersonagemForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = ["nome", "classe", "elemento", "estrelas", "ataque", "defesa", "hp", "descricao", "imagem"]
        help_texts = {"ataque": "3★ ~50 · 4★ ~85 · 5★ ~120", "imagem": "Desenhe o personagem da equipe e envie aqui!"}
