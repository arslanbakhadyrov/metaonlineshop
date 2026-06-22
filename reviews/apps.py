from django.apps import AppConfig


class ReviewsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'reviews'
# Этот класс настраивает приложение reviews: задаёт тип автоматического id и имя приложения для Django.