from django.apps import AppConfig


class ProductsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'products'
# Этот класс настраивает приложение products: задаёт тип автоматического id и имя приложения для Django.