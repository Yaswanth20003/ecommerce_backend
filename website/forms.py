from django import forms
from .models import Product, User

class ProductForm(forms.ModelForm):
    class Meta: 
        model = Product
        fields = ["name", "description", "price"]

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "email"]
