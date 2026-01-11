from django import forms
from .models import Genre

class GameFilterForm(forms.Form):
    search = forms.CharField(required=False, label='Поиск', widget=forms.TextInput(attrs={'placeholder': 'Название игры'}))
    genre = forms.ModelChoiceField(queryset=Genre.objects.all(), required=False, empty_label="Все жанры")
