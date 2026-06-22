from django.contrib import admin
from .models import Cart, CartItem

admin.site.register(Cart)
admin.site.register(CartItem)

# Код импортирует модели Cart и CartItem и регистрирует их в админке, чтобы Django показывал их для управления.