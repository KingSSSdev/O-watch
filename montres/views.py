
from django.shortcuts import render, get_object_or_404
from .models import Montre, Categorie, Couleur

def liste_montres(request):
    montres = Montre.objects.filter(disponible=True).order_by('-date_ajout')
    categories = Categorie.objects.filter(actif=True).order_by('ordre')
    
    context = {
        'montres': montres,
        'categories': categories,
    }
    return render(request, 'montres/liste_montres.html', context)


def montres_par_categorie(request, slug):
    categorie = get_object_or_404(Categorie, slug=slug, actif=True)
    montres = Montre.objects.filter(
        categorie=categorie, 
        disponible=True
    ).order_by('-date_ajout')
    
    categories = Categorie.objects.filter(actif=True).order_by('ordre')
    
    context = {
        'categorie': categorie,
        'montres': montres,
        'categories': categories,
    }
    return render(request, 'montres/categorie.html', context)


def detail_montre(request, reference):
    montre = get_object_or_404(Montre, reference=reference, disponible=True)
    
    # Montres similaires (même catégorie)
    montres_similaires = Montre.objects.filter(
        categorie=montre.categorie,
        disponible=True
    ).exclude(id=montre.id)[:4]
    
    context = {
        'montre': montre,
        'montres_similaires': montres_similaires,
    }
    return render(request, 'montres/detail_montre.html', context)
