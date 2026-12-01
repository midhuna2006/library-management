
from django import forms
from .models import Book
from django.utils import timezone
import re


class BookForm(forms.ModelForm):

    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'isbn',
            'genre',
            'published_year',
            'copies',
            'is_available',
            'description'
        ]

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn']

        if not re.fullmatch(r'\d{10}|\d{13}', isbn):
            raise forms.ValidationError(
                "ISBN must contain exactly 10 or 13 digits."
            )

        return isbn

    def clean_published_year(self):
        year = self.cleaned_data['published_year']

        if year < 1 or year > timezone.now().year:
            raise forms.ValidationError(
                "Enter a valid published year."
            )

        return year

    def clean_copies(self):
        copies = self.cleaned_data['copies']

        if copies < 0:
            raise forms.ValidationError(
                "Number of copies cannot be negative."
            )

        return copies
