from django.urls import path
from . import views

app_name = 'inloggen'

urlpatterns = [
    path('', views.login_view, name='index'),
    path('registreer/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
]
