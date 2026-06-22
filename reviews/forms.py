from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['text']
# Эта форма создаёт поле для текста отзыва и сохраняет его в модель Review.