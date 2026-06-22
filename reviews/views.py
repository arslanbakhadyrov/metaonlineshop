from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product
from .forms import ReviewForm


@login_required
def add_review(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()
    # Код принимает отправленную форму отзыва, проверяет её, добавляет пользователя и товар, затем сохраняет отзыв в базу.
    return redirect('product_detail', product_id=product.id)
# Эта функция добавляет отзыв к товару: берёт текст из формы, привязывает отзыв к пользователю и товару, затем сохраняет его.