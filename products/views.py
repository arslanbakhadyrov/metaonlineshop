from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Category, Product, Favorite
from reviews.models import Review
from reviews.forms import ReviewForm


def home_view(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    query = request.GET.get('q')
# Функция главной страницы получает все категории, все товары и поисковый запрос q из URL.

    if query:
        products = products.filter(name__icontains=query)

    return render(request, 'products/home.html', {
        'categories': categories,
        'products': products
    })


def category_products_view(request, category_id):
    categories = Category.objects.all()
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
# Функция находит выбранную категорию по id и получает только товары, которые относятся к этой категории.

    return render(request, 'products/category_products.html', {
        'categories': categories,
        'category': category,
        'products': products
    })


def product_detail_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    reviews = Review.objects.filter(product=product).order_by('-created_at')
    form = ReviewForm()
# Функция открывает страницу товара, получает сам товар, его отзывы и пустую форму для нового отзыва.

    return render(request, 'products/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form
    })


@login_required
def favorite_list_view(request):
    favorites = Favorite.objects.filter(user=request.user)
    return render(request, 'products/favorites.html', {'favorites': favorites})
# Функция показывает страницу избранного и передаёт в шаблон только товары, добавленные текущим пользователем.


@login_required
def add_to_favorites(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Favorite.objects.get_or_create(user=request.user, product=product)
    return redirect('favorites')
# Функция находит товар по id, добавляет его в избранное текущего пользователя и открывает страницу избранного.


@login_required
def remove_from_favorites(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Favorite.objects.filter(user=request.user, product=product).delete()
    return redirect('favorites')
# Функция находит товар и удаляет его из избранного только у текущего пользователя.

# Этот файл управляет товарами: показывает главную страницу, категории, страницу товара, отзывы и избранное пользователя.