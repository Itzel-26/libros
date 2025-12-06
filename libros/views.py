from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Book
from .forms import BookForm

def home(request):
    return render(request, 'home.html')

@login_required
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            b = form.save(commit=False)
            b.author = 'Francine Rivers'
            b.save()
            messages.success(request, 'Libro guardado correctamente.')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'book_form.html', {'form': form})

def book_list(request):
    q = request.GET.get('q', '').strip()
    genre = request.GET.get('genre', '')
    min_year = request.GET.get('min_year', '')
    max_year = request.GET.get('max_year', '')

    books = Book.objects.all().order_by('-created_at')

    if q:
        books = books.filter(title__icontains=q)
    if genre:
        books = books.filter(genre=genre)
    if min_year:
        try:
            books = books.filter(year__gte=int(min_year))
        except ValueError:
            pass
    if max_year:
        try:
            books = books.filter(year__lte=int(max_year))
        except ValueError:
            pass

    genres = Book._meta.get_field('genre').choices
    return render(request, 'book_list.html', {
        'books': books,
        'genres': genres,
        'q': q,
        'genre_selected': genre,
        'min_year': min_year,
        'max_year': max_year,
    })

@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Libro eliminado.')
        return redirect('book_list')
    return render(request, 'book_confirm_delete.html', {'book': book})
