# # # from django.urls import path
# # # from . import views

# # # urlpatterns = [
# # #     path("", views.home, name="home"),
# # #     path("products/", views.product_list, name="product_list"),
# # #     path("products/add/", views.add_product, name="add_product"),
# # #     path("users/", views.user_list, name="user_list"),
# # #     path("users/add/", views.add_user, name="add_user"),

# # #     path("signup/", views.signup_view, name="signup"),
# # #     path("login/", views.login_view, name="login"),
# # #     path("logout/", views.logout_view, name="logout"),
# # # ]

# # from django.urls import path
# # from . import views

# # urlpatterns = [
# #     path("", views.login_view, name="login"),   # root -> login page
# #     path("home/", views.home, name="home"),
# #     path("products/", views.product_list, name="product_list"),
# #     path("products/add/", views.add_product, name="add_product"),
# #     path("users/", views.user_list, name="user_list"),
# #     path("users/add/", views.add_user, name="add_user"),

# #     # Auth
# #     path("logout/", views.logout_view, name="logout"),
# #     path("signup/", views.signup_view, name="signup"),

# #      path('cart/', views.cart_view, name='cart'),
# #     path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
# #     path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
# #     path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
# # ]

# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from . import views
# from .api_views import ProductViewSet, UserViewSet

# # Router for REST API
# router = DefaultRouter()
# router.register(r'products', ProductViewSet)
# router.register(r'users', UserViewSet)

# urlpatterns = [
#     # Django template views
#     path("", views.login_view, name="login"),   # root -> login page
#     path("home/", views.home, name="home"),

#     # Products
#     path("products/", views.product_list, name="product_list"),
#     path("products/add/", views.add_product, name="add_product"),

#     # Users
#     path("users/", views.user_list, name="user_list"),
#     path("users/add/", views.add_user, name="add_user"),

#     # Auth
#     path("signup/", views.signup_view, name="signup"),
#     path("logout/", views.logout_view, name="logout"),

#     # Cart
#     path("cart/", views.cart_view, name="cart"),
#     path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
#     path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
#     path("cart/update/<int:item_id>/", views.update_cart_item, name="update_cart_item"),

#     # API routes
#     path("api/", include(router.urls)),
# ]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import ProductViewSet, UserViewSet

# Router for REST API
router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'users', UserViewSet)

urlpatterns = [
    # Django template views
    path("", views.login_view, name="login"),   # root -> login page
    path("home/", views.home, name="home"),

    # Products
    path("products/", views.product_list, name="product_list"),
    path("products/add/", views.add_product, name="add_product"),

    # Users
    path("users/", views.user_list, name="user_list"),
    path("users/add/", views.add_user, name="add_user"),

    # Authentication
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),

    # Cart
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/update/<int:item_id>/", views.update_cart_item, name="update_cart_item"),

    # API routes (DRF)
    path("api/", include(router.urls)),
]
