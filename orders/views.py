from django.contrib.auth.decorators  import login_required
from django.db import transaction
from django.shortcuts import redirect
from .models import Order, OrderItem
from cart.cart import Cart
from  products.models import Product


@login_required
@transaction.atomic
def create_order(request):
    cart = Cart(request)

    order = Order.objects.create(user=request.user)

    for product_id, item in cart.cart.items():
        product = Product.objects.get(id=product_id)

        OrderItem.objects.create(
            order=order,
            product=product,
            price=product.price,
            quantity=item["quantity"],

        )
    

    request.session["cart"] = {}

    return redirect("/")
