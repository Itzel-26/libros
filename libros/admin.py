from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'genre', 'language')
    list_filter = ('genre', 'language', 'year')
    search_fields = ('title',)
