from django.shortcuts import render
from .models import Books
# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import(ListView,CreateView,UpdateView,DeleteView)

class BooksListView(ListView):
    model=Books
    template_name = "books/book_list.html"
    context_object_name = "books"

class BooksCreateView(CreateView):
    model=Books
    fields = [
        'name',
        'author',
        'publisher',
        'year'
    ]
    template_name="books/book_form.html"
    success_url=reverse_lazy('book_list')

class BooksUpdateView(UpdateView):
    model = Books
    fields = [
            'name',
            'author',
            'publisher',
            'year'
        ]
    template_name="books/book_form.html"
    success_url=reverse_lazy('book_list')

class BookDeleteView(DeleteView):
    model=Books
    template_name='books/book_delete.html'
    success_url=reverse_lazy('book_list')
