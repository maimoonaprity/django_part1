from django.urls import path
from . import views

urlpatterns = [
     path("books/", views.book_list, name='books'),
     path("", views.say_hello,name = 'home'),
     path("author/", views.author_list, name = 'author'),
     path("category/", views.category_list, name = 'category')

]
