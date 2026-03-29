from django.urls import path
from . import views

app_name = 'panier'

urlpatterns = [
    path('', views.voir_panier, name='voir_panier'),
    path('ajouter/<str:reference>/', views.ajouter_au_panier, name='ajouter'),
    path('modifier/<int:ligne_id>/', views.modifier_quantite, name='modifier'),
    path('supprimer/<int:ligne_id>/', views.supprimer_du_panier, name='supprimer'),
    path('vider/', views.vider_panier, name='vider'),
    path('count/', views.get_panier_count, name='count'),
]