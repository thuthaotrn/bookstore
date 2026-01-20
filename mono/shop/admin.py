from django.contrib import admin
from .models import Customer, Cart, CartItem, Book

admin.site.register(Customer)
admin.site.register(Cart)
admin.site.register(Book)
admin.site.register(CartItem)
