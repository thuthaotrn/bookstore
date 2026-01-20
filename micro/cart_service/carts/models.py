from django.db import models

class Cart(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    customer_id = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


class CartItem(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    cart_id = models.CharField(max_length=50)
    book_id = models.CharField(max_length=50)
    quantity = models.IntegerField()
