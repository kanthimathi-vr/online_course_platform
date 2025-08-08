from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.contrib.auth.views import LogoutView
class LogoutGetAllowedView(LogoutView):
    http_method_names = ['get', 'post']

urlpatterns = [
    path('register/', views.register_view, name='register'),
    
    # Use Django's built-in LoginView with default template location
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
