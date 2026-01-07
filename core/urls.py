from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('map/', views.home, name='map'),
    path('reports/', views.home, name='reports'),
    path('news/', views.home, name='news'),
    path('analytics/', views.home, name='analytics'),
    path('facts/', views.home, name='facts'),
]
