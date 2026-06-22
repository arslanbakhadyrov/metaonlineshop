from django.urls import path
from .views import (
    home_view,
    category_products_view,
    product_detail_view,
    favorite_list_view,
    add_to_favorites,
    remove_from_favorites,
)

urlpatterns = [
    path('', home_view, name='home'),
    path('category/<int:category_id>/', category_products_view, name='category_products'),
    path('product/<int:product_id>/', product_detail_view, name='product_detail'),
    path('favorites/', favorite_list_view, name='favorites'),
    path('favorites/add/<int:product_id>/', add_to_favorites, name='add_to_favorites'),
    path('favorites/remove/<int:product_id>/', remove_from_favorites, name='remove_from_favorites'),
]
# Этот файл связывает URL-адреса магазина с функциями: главная страница, категории, товар, избранное, добавление и удаление избранного.