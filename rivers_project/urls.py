from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from libros import views as libros_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', libros_views.home, name='home'),
    path('libros/', include('libros.urls')),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

]
