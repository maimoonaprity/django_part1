from django.contrib import admin
from . import models


class BookInline(admin.TabularInline):
    model = models.Book
    extra = 2

@admin.register(models.Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id', 'name' ]
    search_fields = ['name__istartswith']
    inlines = [BookInline]
  

@admin.register(models.Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'price']
    search_fields = ['title__istartswith']

@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['genre']
    inlines = [BookInline]