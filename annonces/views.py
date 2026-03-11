from django.shortcuts import render
from .models import imageHero
from montres.models import Montre, Categorie
from django.utils import timezone

# Create your views here

def home(request):
    Hero = imageHero.objects.all().order_by('position')[:3]

    now = timezone.now()
    """annonces = Annonce.objects.filter(
        actif=True,
        date_debut__lte=now,
        date_fin__gte=now
    ).order_by('-date_debut')[:3]"""

    categories = Categorie.objects.filter(actif=True).order_by('ordre')

    montres = Montre.objects.filter(disponible=True).order_by('-date_ajout')[:12]
    context = {  'Hero': Hero
                #, 'annonces': annonces
                , 'categories': categories
                , 'montres': montres
                }

    return render(request,context=context,template_name= 'index.html')