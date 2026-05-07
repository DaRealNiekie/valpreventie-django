from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils import timezone

from .models import Inloggen


def index(request):
    return render(request, "inloggen/index.html")


def sync_inloggen_row(user):
    Inloggen.objects.update_or_create(
        email=user.email,
        defaults={
            "name": user.username,
            "password": user.password,
            "last_login_at": timezone.now(),
        },
    )


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            sync_inloggen_row(user)
            return redirect('home')
        else:
            messages.error(request, 'Ongeldige gebruikersnaam of wachtwoord')
    return render(request, 'inloggen/index.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if not username or not email or not password1:
            messages.error(request, 'Vul alle velden in')
        elif password1 != password2:
            messages.error(request, 'Wachtwoorden komen niet overeen')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Gebruikersnaam bestaat al')
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            sync_inloggen_row(user)
            login(request, user)
            return redirect('home')
    return render(request, 'inloggen/register.html')
