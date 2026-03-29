from django.db import models
from django.contrib.auth.models import User
from montres.models import Montre

class Panier(models.Model):
    """
    Panier d'un utilisateur
    """
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        help_text="Utilisateur (null si panier session)"
    )
    session_key = models.CharField(
        max_length=100, 
        null=True, 
        blank=True,
        help_text="Clé de session pour utilisateurs non connectés"
    )
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Panier"
        verbose_name_plural = "Paniers"

    def __str__(self):
        if self.user:
            return f"Panier de {self.user.username}"
        return f"Panier session {self.session_key}"

    def get_total(self):
        """Calcule le total du panier"""
        total = sum(ligne.get_total() for ligne in self.lignes.all())
        return total

    def get_nombre_articles(self):
        """Compte le nombre total d'articles"""
        return sum(ligne.quantite for ligne in self.lignes.all())


class LignePanier(models.Model):
    """
    Ligne d'article dans le panier
    """
    panier = models.ForeignKey(
        Panier, 
        on_delete=models.CASCADE, 
        related_name='lignes'
    )
    montre = models.ForeignKey(
        Montre, 
        on_delete=models.CASCADE
    )
    quantite = models.PositiveIntegerField(default=1)
    date_ajout = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Ligne de panier"
        verbose_name_plural = "Lignes de panier"
        unique_together = ('panier', 'montre')  # Une montre = une ligne

    def __str__(self):
        return f"{self.quantite}x {self.montre.nom}"

    def get_total(self):
        """Calcule le total de la ligne"""
        return self.quantite * self.montre.prix