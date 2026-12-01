
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from django.db.models import Q

from .models import Book, Genre
from .forms import BookForm

def home(request):
    return render(request, 'catalog/home.html')

def books(request):
    all_books = Book.objects.all().order_by('id')
    search = request.GET.get('search')
    genre = request.GET.get('genre')
    if search:
        all_books = all_books.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search) |
            Q(isbn__icontains=search)
        )
    if genre:
        all_books = all_books.filter(genre__id=genre)
    genres = Genre.objects.all()
    paginator = Paginator(all_books, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'catalog/books.html', {
        'books': page_obj,
        'genres': genres,
        'search': search,
        'selected_genre': genre
    })

def get_book(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'catalog/book.html', {
        'book': book
    })

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'catalog/add_book.html', {
        'form': form
    })

def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'catalog/edit.html', {
        'form': form,
        'book': book
    })

def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('book_list')
    return render(request, 'catalog/delete_book.html', {
        'book': book
    })
