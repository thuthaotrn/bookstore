import requests
from .models import CartItem

PRODUCT_SERVICE_URL = "http://127.0.0.1:8002/api/books/"

class CartService:

    @staticmethod
    def add_to_cart(cart_id, book_id, quantity):
        # gọi Product Service
        response = requests.get(f"{PRODUCT_SERVICE_URL}{book_id}/")
        if response.status_code != 200:
            raise Exception("Book not found")

        book = response.json()

        if book["stock"] < quantity:
            raise Exception("Out of stock")

        CartItem.objects.create(
            id=f"{cart_id}_{book_id}",
            cart_id=cart_id,
            book_id=book_id,
            quantity=quantity
        )
