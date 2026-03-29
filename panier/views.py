from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from .models import Panier, LignePanier
from montres.models import Montre


def get_or_create_panier(request):
    """
    Récupère ou crée le panier de l'utilisateur
    """
    if request.user.is_authenticated:
        # Utilisateur connecté
        panier, created = Panier.objects.get_or_create(user=request.user)
    else:
        # Utilisateur non connecté (session)
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        panier, created = Panier.objects.get_or_create(session_key=session_key)
    
    return panier


def voir_panier(request):
    """
    Affiche le panier
    """
    panier = get_or_create_panier(request)
    lignes = panier.lignes.all()
    
    context = {
        'panier': panier,
        'lignes': lignes,
    }
    return render(request, 'panier/panier.html', context)


def ajouter_au_panier(request, reference):
    """
    Ajoute une montre au panier
    """
    montre = get_object_or_404(Montre, reference=reference, disponible=True)
    panier = get_or_create_panier(request)
    
    # Vérifier si la montre est déjà dans le panier
    ligne, created = LignePanier.objects.get_or_create(
        panier=panier,
        montre=montre,
        defaults={'quantite': 1}
    )
    
    if not created:
        # La montre existe déjà, on augmente la quantité
        ligne.quantite += 1
        ligne.save()
        messages.success(request, f"Quantité de {montre.nom} mise à jour !")
    else:
        messages.success(request, f"{montre.nom} ajouté au panier !")
    
    # Rediriger vers la page précédente ou le panier
    next_url = request.GET.get('next', 'panier:voir_panier')
    return redirect(next_url)


def modifier_quantite(request, ligne_id):
    """
    Modifie la quantité d'une ligne du panier
    """
    ligne = get_object_or_404(LignePanier, id=ligne_id)
    panier = get_or_create_panier(request)
    
    # Vérifier que la ligne appartient bien au panier de l'utilisateur
    if ligne.panier != panier:
        messages.error(request, "Erreur : cette ligne ne vous appartient pas.")
        return redirect('panier:voir_panier')
    
    action = request.POST.get('action')
    
    if action == 'augmenter':
        ligne.quantite += 1
        ligne.save()
        messages.success(request, "Quantité mise à jour !")
    
    elif action == 'diminuer':
        if ligne.quantite > 1:
            ligne.quantite -= 1
            ligne.save()
            messages.success(request, "Quantité mise à jour !")
        else:
            # Si quantité = 1, on supprime la ligne
            ligne.delete()
            messages.success(request, f"{ligne.montre.nom} retiré du panier.")
    
    return redirect('panier:voir_panier')


def supprimer_du_panier(request, ligne_id):
    """
    Supprime une ligne du panier
    """
    ligne = get_object_or_404(LignePanier, id=ligne_id)
    panier = get_or_create_panier(request)
    
    # Vérifier que la ligne appartient bien au panier de l'utilisateur
    if ligne.panier != panier:
        messages.error(request, "Erreur : cette ligne ne vous appartient pas.")
        return redirect('panier:voir_panier')
    
    nom_montre = ligne.montre.nom
    ligne.delete()
    messages.success(request, f"{nom_montre} retiré du panier.")
    
    return redirect('panier:voir_panier')


def vider_panier(request):
    """
    Vide tout le panier
    """
    panier = get_or_create_panier(request)
    panier.lignes.all().delete()
    messages.success(request, "Votre panier a été vidé.")
    
    return redirect('panier:voir_panier')


def get_panier_count(request):
    """
    Retourne le nombre d'articles dans le panier (pour l'icône)
    """
    panier = get_or_create_panier(request)
    count = panier.get_nombre_articles()
    return JsonResponse({'count': count})