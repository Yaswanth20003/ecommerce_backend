from rest_framework import viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Product, User, Cart, CartItem
from .serializers import ProductSerializer, UserSerializer

# ---------------- ViewSets for DRF ----------------
class ProductViewSet(viewsets.ModelViewSet):
    """
    API endpoint for CRUD operations on Products.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint for CRUD operations on Users.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer


# ---------------- Cart API Endpoints ----------------
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_to_cart_api(request, product_id):
    """
    Add a product to the authenticated user's cart.
    If the product already exists in cart, increment quantity.
    """
    user = request.user
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return Response({"success": True, "quantity": cart_item.quantity})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def remove_from_cart_api(request, item_id):
    """
    Remove a CartItem from the user's cart.
    """
    user = request.user
    cart = get_object_or_404(Cart, user=user)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    return Response({"success": True})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def update_cart_item_api(request, item_id):
    """
    Update quantity of a CartItem.
    """
    user = request.user
    cart = get_object_or_404(Cart, user=user)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    quantity = request.data.get("quantity", 1)
    quantity = int(quantity)
    if quantity > 0:
        item.quantity = quantity
        item.save()
    else:
        item.delete()
    return Response({"success": True, "quantity": quantity})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def cart_list_api(request):
    """
    Get all items in the authenticated user's cart.
    """
    user = request.user
    cart, _ = Cart.objects.get_or_create(user=user)
    items = cart.items.all()
    cart_data = []
    for item in items:
        cart_data.append({
            "id": item.id,
            "product": {
                "id": item.product.id,
                "name": item.product.name,
                "price": float(item.product.price),
            },
            "quantity": item.quantity,
            "total_price": float(item.total_price()),
        })
    return Response({"cart_items": cart_data, "total_price": float(cart.total_price())})
