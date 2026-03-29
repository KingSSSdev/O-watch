from django.urls import path
from . import views

app_name = 'annonces'  

urlpatterns = [
    path('', views.index, name='index'),
]