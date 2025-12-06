from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'year', 'genre', 'language', 'sinopsis']
        widgets = {
            'sinopsis': forms.Textarea(attrs={'rows':3}),
        }
