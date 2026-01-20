from django.db import models

class Customer(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    userName = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    phoneNumber = models.CharField(max_length=15)
    dob = models.DateField()

    def __str__(self):
        return self.userName


class Cart(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


class Book(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    price = models.FloatField()
    stock = models.IntegerField()


class CartItem(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField()
