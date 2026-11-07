from django.urls import path, include
from django.views import View

from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.home, name='home'),
    path('my_form/', views.CreateCreateView.as_view(), name= 'my_form'),
    path('shape/', views.CreateListView.as_view(), name='shape'),
]