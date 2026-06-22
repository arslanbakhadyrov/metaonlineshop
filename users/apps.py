from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
# Этот класс настраивает приложение users: задаёт тип автоматического id и имя приложения для Django.