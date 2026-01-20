from django.db import models

class Book(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    price = models.FloatField()
    stock = models.IntegerField()
