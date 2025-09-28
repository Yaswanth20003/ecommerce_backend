from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Product, User, Cart, CartItem
from .forms import ProductForm, UserForm

# ---------------- Home ----------------
@login_required(login_url="login")
def home(request):
    return render(request, "website/home.html")

# ---------------- Products ----------------
@login_required(login_url="login")
def product_list(request):
    products = Product.objects.all()
    return render(request, "website/products/product_list.html", {"products": products})

@login_required(login_url="login")
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "website/products/add_product.html", {"form": form})

# ---------------- Users ----------------
@login_required(login_url="login")
def user_list(request):
    users = User.objects.all()
    return render(request, "website/users/user_list.html", {"users": users})

@login_required(login_url="login")
def add_user(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("user_list")
    else:
        form = UserForm()
    return render(request, "website/users/add_user.html", {"form": form})

# ---------------- Authentication ----------------
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request, "website/auth/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("login")

def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "website/auth/signup.html", {"form": form})

# ---------------- Cart ----------------
@login_required(login_url="login")
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    return render(request, "website/cart/cart.html", {"items": items})

# @login_required(login_url="login")
# def add_to_cart(request, product_id):
#     product = get_object_or_404(Product, id=product_id)
#     cart, created = Cart.objects.get_or_create(user=request.user)
#     cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
#     if not created:
#         cart_item.quantity += 1
#         cart_item.save()
#     return redirect("cart")
@login_required(login_url="login")
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    # Instead of redirecting to cart, redirect back to product list
    return redirect("product_list")  # ← change this

@login_required(login_url="login")
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect("cart")

@login_required(login_url="login")
def update_cart_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1))
        if quantity > 0:
            item.quantity = quantity
            item.save()
        else:
            item.delete()
    return redirect("cart")
