from django.shortcuts import render
from .models import Product
from categories.models import Category

def add_product(request):
    category = Category.objects.first()
    Product.objects.create(
        name="Sample Product",
        price=999.99,
        category=category,
        description="Test item."
    )
    return render(request, "products/add_success.html")


def all_products(request):
    products = Product.objects.all()
    return render(request, "products/products_list.html", {"products": products})