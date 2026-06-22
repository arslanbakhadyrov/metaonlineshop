from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
# Наследуемся от models.Model, чтобы Django считал Cart моделью базы данных и создал для неё таблицу.

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
# CartItem хранит товар в корзине: к какой корзине относится, какой это продукт и сколько его добавлено.