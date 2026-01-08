from django.shortcuts import redirect, get_object_or_404
from products.models import Product
from .cart import Cart


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)

    cart.add(product.id)
    return redirect("/")
