from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet, BookViewSet, CartViewSet, CartItemViewSet

router = DefaultRouter()
router.register("customers", CustomerViewSet)
router.register("books", BookViewSet)
router.register("carts", CartViewSet)
router.register("cart-items", CartItemViewSet)

urlpatterns = router.urls
