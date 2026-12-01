from django.db import models

class Genre(models.Model):
    name=models.CharField(max_length=20)
    def __str__(self):
        return f'Genre: {self.name}'

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    genre = models.ForeignKey(Genre,on_delete=models.CASCADE,related_name='books')
    published_year = models.IntegerField()
    copies = models.IntegerField(default=1)
    is_available = models.BooleanField(default=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f'Book : {self.title}'