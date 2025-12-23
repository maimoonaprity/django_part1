from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    genre = models.CharField(max_length=255)

    def __str__(self):
        return self.genre

class Book(models.Model):
    title = models.CharField(max_length= 255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    author = models.ForeignKey(Author, on_delete=models.PROTECT,
                                null= True, blank=True,
                                related_name="books")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null= True, blank=True)


    def __str__(self):
        return self.title
    
