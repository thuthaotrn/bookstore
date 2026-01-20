from rest_framework.views import APIView
from rest_framework.response import Response
from application.services import CartService

class AddToCartView(APIView):
    def post(self, request):
        cart_id = request.data["cart_id"]
        book_id = request.data["book_id"]
        quantity = request.data["quantity"]

        CartService.add_to_cart(cart_id, book_id, quantity)
        return Response({"message": "Added to cart"})
