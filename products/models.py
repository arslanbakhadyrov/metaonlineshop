from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)
# Модель Category хранит категории товаров, где name — название категории.

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to='products/')
# Модель Product хранит товар: его категорию, название, описание, цену и изображение.

    def __str__(self):
        return self.name


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
# Модель Favorite хранит связь между пользователем и товаром, который он добавил в избранное.

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"
# Этот файл создаёт модели категорий, товаров и избранного, связывая товары с категориями, а избранное — с пользователями.