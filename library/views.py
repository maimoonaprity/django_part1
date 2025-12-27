from django.shortcuts import render
from django.http import HttpResponse
from .models import Book, Category, Author

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books.html',{'books': books} )

def say_hello(request):
    return render(request,'home.html' )

def author_list(request):
    authors = Author.objects.all()
    books = Book.objects.all()
    authors = Author.objects.all()
    return render(request, 'author.html', {'authors': authors, 'books': books})

def category_list(request):
    categorys = Category.objects.all()
    books = Book.objects.all()
    return render(request, 'category.html',{'categorys' : categorys, 'books':books})



