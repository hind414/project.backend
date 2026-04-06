from django.urls import path
from django.views.generic import RedirectView  # Import this!
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # 1. This line says: If the path is empty, go to the login page
    path('', RedirectView.as_view(url='login/')),

    # 2. Your existing paths
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_expense, name='add_expense'),
]