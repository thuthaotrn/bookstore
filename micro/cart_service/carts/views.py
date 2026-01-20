from rest_framework.views import APIView
from rest_framework.response import Response
from .services import CartService

class AddToCartView(APIView):
    def post(self, request):
        CartService.add_to_cart(
            request.data["cart_id"],
            request.data["book_id"],
            request.data["quantity"]
        )
        return Response({"message": "Added to cart"})
