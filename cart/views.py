from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from products.models import Product


@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)
# Функция открывает корзину текущего пользователя, создаёт её при необходимости и получает все товары внутри неё.

    total = 0
    for item in items:
        total += item.product.price * item.quantity

    return render(request, 'cart/cart.html', {'items': items, 'total': total})


@login_required
def add_to_cart(request, product_id):
    cart, created = Cart.objects.get_or_create(user=request.user)
    product = get_object_or_404(Product, id=product_id)
# Функция проверяет вход пользователя, находит или создаёт его корзину и получает товар по id для добавления.

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart')


@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    return redirect('cart')
# Функция находит товар только в корзине текущего пользователя, удаляет его и возвращает на страницу корзины.


@login_required
def update_cart_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
# Функция проверяет вход пользователя и находит товар только в корзине текущего пользователя для изменения количества.

    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            item.quantity = quantity
            item.save()
        else:
            item.delete()

    return redirect('cart')
# Этот файл управляет корзиной: показывает товары пользователя, добавляет товар, удаляет его и изменяет количество.