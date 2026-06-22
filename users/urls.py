from django.urls import path
from .views import register_view

urlpatterns = [
    path('register/', register_view, name='register'),
]
# Этот файл связывает URL register/ с функцией register_view, которая открывает и обрабатывает страницу регистрации.