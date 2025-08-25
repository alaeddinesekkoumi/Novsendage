"""
URL configuration for the my_project project.

The `urlpatterns` list routes URLs to views. For more information, please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/

Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')

Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')

Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from hopp import views as hopp_views
from django.contrib.auth import views as auth_views
from hopp.views import send_invitation

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', hopp_views.home, name='home'),
    path('create/', hopp_views.create, name='create'),
    path('vote/<int:hopp_id>/', hopp_views.vote, name='vote'),
    path('results/<int:hopp_id>/', hopp_views.results, name='results'),
    path('delete/<int:hopp_id>/', hopp_views.delete_hopp, name='delete_hopp'),
    path('register/', hopp_views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='hopp/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('my_hopps/', hopp_views.my_hopps, name='my_hopps'),
    path('edit/<int:hopp_id>/', hopp_views.edit_hopp, name='edit_hopp'),
    path('send/', send_invitation, name='send_invitation'),
]