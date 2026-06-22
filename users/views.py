from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
# Функция обрабатывает регистрацию: показывает пустую форму, принимает данные, создаёт пользователя, сразу выполняет вход и отправляет на главную.

    return render(request, 'users/register.html', {'form': form})
# Эта функция показывает форму регистрации, сохраняет нового пользователя, сразу выполняет вход и отправляет его на главную страницу.