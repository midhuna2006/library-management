
from django.urls import path
from . import views

urlpatterns = [
    path('', views.books, name='book_list'),
    path('books/', views.books, name='view_books'),
    path('books/<int:id>/', views.get_book, name='book_detail'),
    path('books/<int:id>/edit/', views.edit_book, name='edit_book'),
    path('books/<int:id>/delete/', views.delete_book, name='delete_book'),
    path('add/', views.add_book, name='add_book'),
]
