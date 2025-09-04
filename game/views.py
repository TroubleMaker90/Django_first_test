from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from rest_framework import viewsets
from .models import CustomUser
from .serializers import UserSerializer

def registration(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST) # передаём данные из формы
        if form.is_valid():                   # Django сам всё проверяет
            form.save()                       # создаёт пользователя
            return redirect('login')          # перенаправляем на страницу входа
    else:
        form = UserCreationForm()             # создаём пустую форму для отображения на странице

    return render(request, 'register.html', {'form': form})

def hello(request, name):
    return HttpResponse(f"Привет, {name}")

def greet(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            return HttpResponse(f"Привет, {name}!")
        return HttpResponse("Имя не указано")
    return HttpResponse('Отправьте POST-запрос')


class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer