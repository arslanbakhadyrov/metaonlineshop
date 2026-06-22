from django.urls import path
from .views import add_review

urlpatterns = [
    path('add/<int:product_id>/', add_review, name='add_review'),
]
# Этот файл создаёт URL для добавления отзыва к конкретному товару по его id.