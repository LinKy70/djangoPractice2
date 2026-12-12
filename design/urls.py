from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.ApplicationListView.as_view(), name='index'),
    path('register/', views.UserRegisterView.as_view(), name='register'), 
    path('application/create/', views.ApplicationCreateView.as_view(), name='app_create'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('application/<int:pk>/delete/', views.ApplicationDeleteView.as_view(), name='app_delete'),
    path('login/', auth_views.LoginView.as_view(template_name='design/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),
]

