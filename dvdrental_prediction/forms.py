from django import forms
from .models import Category

class MovieSearchForm(forms.Form):
    actor_name = forms.CharField(
        label='Nama Aktor', 
        max_length=100, 
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Contoh: Nick'})
    )
    # Menambah pilihan kategori di form pencarian
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(), 
        required=False, 
        label='Kategori',
        empty_label="-- Pilih Kategori --"
    )