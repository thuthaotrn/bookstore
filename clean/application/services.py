from infrastructure.models import Cart, CartItem, Book

class CartService:

    @staticmethod
    def add_to_cart(cart_id, book_id, quantity):
        cart = Cart.objects.get(id=cart_id)
        book = Book.objects.get(id=book_id)

        if book.stock < quantity:
            raise Exception("Not enough stock")

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            book=book,
            defaults={"quantity": quantity}
        )

        if not created:
            item.quantity += quantity

        item.save()
        return item
