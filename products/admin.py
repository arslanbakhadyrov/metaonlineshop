from django.contrib import admin
from .models import *

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Favorite)
# Код регистрирует модели Category, Product и Favorite в Django Admin, чтобы ими можно было управлять через админ-панель.