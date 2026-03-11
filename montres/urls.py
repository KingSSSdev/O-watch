from django.urls import path
from . import views

app_name = 'montres'

urlpatterns = [
    # Liste de toutes les montres
    path('', views.liste_montres, name='liste'),
    # Montres par catégorie
    path('categorie/<slug:slug>/', views.montres_par_categorie, name='categorie'),
    # Détail d'une montre
    path('<str:reference>/', views.detail_montre, name='detail'),
]