from django.contrib import admin
from .models import Review

admin.site.register(Review)
# Код добавляет модель Review в админ-панель, чтобы через Django Admin можно было управлять отзывами.