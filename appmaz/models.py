from django.db import models

class Author(models.Model):
    name = models.CharField()
    
class Publisher(models.Model):
    name = models.CharField()
    
class Book(models.Model):
    name = models.CharField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)