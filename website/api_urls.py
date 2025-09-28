from django.urls import path
from rest_framework.routers import DefaultRouter
from .api_views import ProductViewSet, UserViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .api_views import add_to_cart_api
# Create a DRF router and register viewsets
router = DefaultRouter()
router.register(r"products", ProductViewSet)
router.register(r"users", UserViewSet)

# Include router URLs
urlpatterns = router.urls

# Add JWT token endpoints
urlpatterns += [
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("cart/add/<int:product_id>/", add_to_cart_api, name="add_to_cart_api"),
]
