from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from django.utils.text import slugify


class Categorie(models.Model):
    """
    Catégories de montres affichées sur le site
    """
    nom = models.CharField(
        max_length=100,
        unique=True,
        help_text="Nom de la catégorie"
    )
    description = models.TextField(
        blank=True,
        help_text="Description de la catégorie"
    )
    image = models.ImageField(
        upload_to='categories/',
        help_text="Image représentative de la catégorie"
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        help_text="Slug pour l'URL de la catégorie"
    )
    ordre = models.IntegerField(
        default=1,
        help_text="Ordre d'affichage de la catégorie"
    )
    actif = models.BooleanField(
        default=True,
        help_text="Indique si la catégorie est active ou non"
    )
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

class Couleur(models.Model):
    nom = models.CharField(
        max_length=50,
        unique=True,
        help_text="Nom de la couleur (ex: Noir, Argent, Or rose)"
    )
    code_hex = models.CharField(
        max_length=7,
        help_text="Code couleur hexadécimal (ex: #000000)"
    )
    
    class Meta:
        verbose_name = "Couleur"
        verbose_name_plural = "Couleurs"
        ordering = ['nom']
    
    def __str__(self):
        return self.nom
class Montre(models.Model):
    # Choix pour le statut - DOIT ÊTRE DÉFINI AVANT D'ÊTRE UTILISÉ
    STATUT_CHOICES = [
        ('normal', 'Normal'),
        ('nouveau', 'Nouveauté'),
        ('best_seller', 'Best Seller'),
        ('edition_limitee', 'Édition Limitée'),
        ('promo', 'En Promotion'),
    ]
    
    MOUVEMENT_CHOICES = [
        ('quartz', 'Quartz'),
        ('automatique', 'Automatique'),
        ('mecanique', 'Mécanique'),
        ('connectee', 'Connectée'),
    ]
    
    # Infos principales
    nom = models.CharField(
        max_length=200,
        help_text="Nom de la montre"
    )
    reference = models.CharField(
        max_length=100,
        unique=True,
        help_text="Référence unique du produit"
    )
    marque = models.CharField(
        max_length=100,
        help_text="Marque de la montre"
    )
    
    # Catégorie et statut
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.CASCADE,
        help_text="Catégorie de la montre",
        related_name='montres',
        default=1
    )
    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='normal',
        help_text="Statut d'affichage sur le site"
    )
    
    # Prix
    prix = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Prix actuel en euros"
    )
    prix_barre = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        help_text="Prix avant réduction (optionnel)"
    )
    
    # Descriptions
    description_courte = models.CharField(
        max_length=300,
        blank=True,
        help_text="Description courte pour les cartes produit"
    )
    description_longue = models.TextField(
        blank=True,
        help_text="Description détaillée complète"
    )
    
    # Images
    image_principale = models.ImageField(
        upload_to='montres/',
        help_text="Image principale de la montre"
    )
    image_2 = models.ImageField(
        upload_to='montres/',
        blank=True,
        null=True,
        help_text="Image secondaire (optionnel)"
    )
    image_3 = models.ImageField(
        upload_to='montres/',
        blank=True,
        null=True,
        help_text="Image tertiaire (optionnel)"
    )
    #choix de couleurs disponibles pour la montre
    couleurs = models.ManyToManyField(
        Couleur,
        blank=True,
        related_name='montres',
        help_text="Couleurs disponibles pour cette montre"
    )
    # Caractéristiques techniques
    mouvement = models.CharField(
        max_length=20,
        blank=True,
        choices=MOUVEMENT_CHOICES,
        help_text="Type de mouvement"
    )
    matiere_boitier = models.CharField(
        max_length=100,
        blank=True,
        help_text="Matière du boîtier (ex: Acier inoxydable)"
    )
    matiere_bracelet = models.CharField(
        max_length=100,
        blank=True,
        help_text="Matière du bracelet (ex: Cuir, Acier)"
    )
    diametre = models.CharField(
        max_length=50,
        blank=True,
        help_text="Diamètre en mm (ex: 42mm)"
    )
    etancheite = models.CharField(
        max_length=50,
        blank=True,
        help_text="Étanchéité (ex: 50m, 100m, 300m)"
    )
    
    # Stock
    stock = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Quantité en stock"
    )
    disponible = models.BooleanField(
        default=True,
        help_text="Disponible à la vente"
    )
    
    # Métadonnées
    date_ajout = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Montre"
        verbose_name_plural = "Montres"
        ordering = ['-date_ajout']

    def __str__(self):
        return f"{self.marque} {self.nom} - {self.reference}"
    
    def en_stock(self):
        """Vérifie si la montre est en stock"""
        return self.stock > 0
    
    def pourcentage_reduction(self):
        """Calcule le pourcentage de réduction"""
        if self.prix_barre and self.prix_barre > self.prix:
            return int(((self.prix_barre - self.prix) / self.prix_barre) * 100)
        return 0
    
    def get_badge_display(self):
        """Retourne le texte du badge à afficher"""
        badges = {
            'nouveau': 'Nouveau',
            'best_seller': 'Best Seller',
            'edition_limitee': 'Édition Limitée',
            'promo': 'Promo',
        }
        return badges.get(self.statut, '')


class Promotion(models.Model):
    """
    Promotions pour le carousel de la page d'accueil
    """
    
    TYPE_CHOICES = [
        ('vente_flash', 'Vente Flash'),
        ('reduction', 'Réduction'),
        ('nouveaute', 'Nouveauté'),
        ('edition_limitee', 'Édition Limitée'),
    ]
    
    # Informations principales
    titre = models.CharField(
        max_length=200,
        help_text="Titre de la promotion"
    )
    sous_titre = models.CharField(
        max_length=200,
        blank=True,
        help_text="Sous-titre (optionnel)"
    )
    description = models.TextField(
        help_text="Description de la promotion"
    )
    type_promotion = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default='reduction',
        help_text="Type de promotion"
    )
    
    # Image
    image = models.ImageField(
        upload_to='promotions/',
        help_text="Image de la promotion (recommandé: 1920x800px)"
    )
    
    # Réduction
    pourcentage_reduction = models.IntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(99)],
        help_text="Pourcentage de réduction (1-99%%)"
    )
    
    # Dates
    date_debut = models.DateTimeField(
        help_text="Date et heure de début"
    )
    date_fin = models.DateTimeField(
        help_text="Date et heure de fin"
    )
    
    # Lien
    lien = models.URLField(
        blank=True,
        help_text="Lien vers la page de la promo (optionnel)"
    )
    
    # Affichage
    actif = models.BooleanField(
        default=True,
        help_text="Afficher cette promotion"
    )
    ordre = models.IntegerField(
        default=1,
        help_text="Ordre d'affichage (1 = premier)"
    )
    
    class Meta:
        verbose_name = "Promotion"
        verbose_name_plural = "Promotions"
        ordering = ['ordre', '-date_debut']

    def __str__(self):
        return f"{self.titre} ({self.type_promotion})"
    
    def est_active(self):
        """Vérifie si la promotion est actuellement active"""
        now = timezone.now()
        return self.actif and self.date_debut <= now <= self.date_fin
    
    def temps_restant(self):
        """Retourne le temps restant en jours"""
        if self.est_active():
            delta = self.date_fin - timezone.now()
            return delta.days
        return 0
    
    def get_badge_text(self):
        """Retourne le texte du badge"""
        badges = {
            'vente_flash': 'Vente Flash',
            'reduction': 'Réduction',
            'nouveaute': 'Nouveauté',
            'edition_limitee': 'Édition Limitée',
        }
        return badges.get(self.type_promotion, self.type_promotion)
