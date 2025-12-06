from django.db import models
from django.urls import reverse

GENRE_CHOICES = [
    ('Drama', 'Drama'),
    ('Romance', 'Romance'),
    ('Histórico', 'Histórico'),
    ('Inspiracional', 'Inspiracional'),
    ('Otra', 'Otra'),
]

class Book(models.Model):
    title = models.CharField('Título', max_length=200)
    author = models.CharField('Autor', max_length=100, default='Francine Rivers')
    year = models.PositiveIntegerField('Año de publicación', null=True, blank=True)
    genre = models.CharField('Género', max_length=50, choices=GENRE_CHOICES, default='Romance')
    language = models.CharField('Idioma', max_length=50, default='Español')
    sinopsis = models.TextField('Sinopsis', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.year})"

    def get_delete_url(self):
        return reverse('book_delete', args=[str(self.id)])
