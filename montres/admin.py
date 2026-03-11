from django.contrib import admin

# Register your models here.
# montres/admin.py

from django.contrib import admin
from django.utils.html import format_html
from .models import Categorie, Montre, Promotion

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'slug', 'ordre', 'actif', 'nombre_montres']
    list_editable = ['ordre', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']
    prepopulated_fields = {'slug': ('nom',)}
    
    fieldsets = (
        ('Informations principales', {
            'fields': ('nom', 'slug', 'description')
        }),
        ('Image', {
            'fields': ('image',)
        }),
        ('Affichage', {
            'fields': ('ordre', 'actif')
        }),
    )
    
    def nombre_montres(self, obj):
        count = obj.montres.count()
        return format_html(
            '<span style="background: #667eea; color: white; padding: 3px 10px; border-radius: 10px;">{}</span>',
            count
        )
    nombre_montres.short_description = "Nombre de montres"


@admin.register(Montre)
class MontreAdmin(admin.ModelAdmin):
    list_display = [
        'apercu_image',
        'nom',
        'reference',
        'marque',
        'categorie',
        'statut_badge',
        'prix_affichage',
        'stock',
        'en_stock',
        'disponible'
    ]
    
    list_filter = [
        'categorie',
        'statut',
        'mouvement',
        'disponible',
        'date_ajout'
    ]
    
    list_editable = ['disponible', 'stock']
    
    search_fields = [
        'nom',
        'reference',
        'marque',
        'description_courte',
        'description_longue'
    ]
    
    readonly_fields = ['date_ajout', 'date_modification', 'apercu_grande_image']

    filter_horizontal = ['couleurs']
    
    fieldsets = (
        (' Informations Principales', {
            'fields': ('nom', 'reference', 'marque')
        }),
        (' Catégorie et Statut', {
            'fields': ('categorie', 'statut'),
            'description': 'Définissez la catégorie et le badge qui sera affiché'
        }),
        (' Prix', {
            'fields': ('prix', 'prix_barre'),
            'description': 'Prix actuel et prix barré (si en promotion)'
        }),
        (' Description', {
            'fields': ('description_courte', 'description_longue')
        }),
        (' Images', {
            'fields': ('image_principale', 'apercu_grande_image', 'image_2', 'image_3'),
            'description': 'Image principale obligatoire, les autres sont optionnelles'
        }),
        (' Couleurs', {
            'fields': ('couleurs',)
        }),
        (' Caractéristiques Techniques', {
            'fields': (
                'mouvement',
                'matiere_boitier',
                'matiere_bracelet',
                'diametre',
                'etancheite'
            ),
            'classes': ('collapse',)
        }),
        (' Stock et Disponibilité', {
            'fields': ('stock', 'disponible')
        }),
        (' Métadonnées', {
            'fields': ('date_ajout', 'date_modification'),
            'classes': ('collapse',)
        }),
    )
    
    def apercu_image(self, obj):
        if obj.image_principale:
            return format_html(
                '<img src="{}" style="width: 80px; height: 80px; object-fit: cover; border-radius: 8px;"/>',
                obj.image_principale.url
            )
        return "Pas d'image"
    apercu_image.short_description = "Aperçu"
    
    def apercu_grande_image(self, obj):
        if obj.image_principale:
            return format_html(
                '<img src="{}" style="max-width: 400px; border-radius: 12px;"/>',
                obj.image_principale.url
            )
        return "Pas d'image"
    apercu_grande_image.short_description = "Aperçu de l'image"
    
    def statut_badge(self, obj):
        colors = {
            'nouveau': '#10b981',
            'best_seller': '#f59e0b',
            'edition_limitee': '#8b5cf6',
            'promo': '#ef4444',
            'normal': '#6b7280'
        }
        color = colors.get(obj.statut, '#6b7280')
        badge_text = obj.get_badge_display() or 'Normal'
        
        return format_html(
            '<span style="background: {}; color: white; padding: 5px 12px; border-radius: 12px; font-size: 11px; font-weight: 600;">{}</span>',
            color,
            badge_text
        )
    statut_badge.short_description = "Statut"
    
    def prix_affichage(self, obj):
        if obj.prix_barre and obj.prix_barre > obj.prix:
            reduction = obj.pourcentage_reduction()
            return format_html(
                '<div style="line-height: 1.4;">'
                '<span style="text-decoration: line-through; color: #999; font-size: 12px;">{} €</span><br>'
                '<strong style="color: #ef4444; font-size: 16px;">{} €</strong> '
                '<span style="background: #ef4444; color: white; padding: 2px 8px; border-radius: 8px; font-size: 11px;">-{}%</span>'
                '</div>',
                obj.prix_barre,
                obj.prix,
                reduction
            )
        return format_html('<strong style="font-size: 16px;">{} €</strong>', obj.prix)
    prix_affichage.short_description = "Prix"
    
    actions = ['activer_montres', 'desactiver_montres', 'marquer_nouveau', 'marquer_best_seller']
    
    def activer_montres(self, request, queryset):
        updated = queryset.update(disponible=True)
        self.message_user(request, f"{updated} montre(s) activée(s)")
    activer_montres.short_description = "Activer les montres sélectionnées"
    
    def desactiver_montres(self, request, queryset):
        updated = queryset.update(disponible=False)
        self.message_user(request, f"{updated} montre(s) désactivée(s)")
    desactiver_montres.short_description = " Désactiver les montres sélectionnées"
    
    def marquer_nouveau(self, request, queryset):
        updated = queryset.update(statut='nouveau')
        self.message_user(request, f"{updated} montre(s) marquée(s) comme nouveauté")
    marquer_nouveau.short_description = " Marquer comme 'Nouveauté'"
    
    def marquer_best_seller(self, request, queryset):
        updated = queryset.update(statut='best_seller')
        self.message_user(request, f"{updated} montre(s) marquée(s) comme best seller")
    marquer_best_seller.short_description = " Marquer comme 'Best Seller'"


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = [
        'apercu_image',
        'titre',
        'type_badge',
        'reduction_badge',
        'periode',
        'est_active',
        'actif',
        'ordre'
    ]
    
    list_filter = ['type_promotion', 'actif', 'date_debut', 'date_fin']
    
    list_editable = ['actif', 'ordre']
    
    search_fields = ['titre', 'sous_titre', 'description']
    
    readonly_fields = ['apercu_grande_image', 'temps_restant_display']
    
    fieldsets = (
        (' Informations Principales', {
            'fields': ('titre', 'sous_titre', 'description', 'type_promotion')
        }),
        (' Image', {
            'fields': ('image', 'apercu_grande_image')
        }),
        (' Réduction', {
            'fields': ('pourcentage_reduction',),
            'description': 'Laissez vide si pas de réduction'
        }),
        (' Dates', {
            'fields': ('date_debut', 'date_fin', 'temps_restant_display'),
            'description': 'Définissez la période de validité de la promotion'
        }),
        (' Lien', {
            'fields': ('lien',),
            'description': 'Lien vers la page de destination (optionnel)'
        }),
        (' Affichage', {
            'fields': ('actif', 'ordre')
        }),
    )
    
    def apercu_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 120px; height: auto; border-radius: 8px;"/>',
                obj.image.url
            )
        return "Pas d'image"
    apercu_image.short_description = "Aperçu"
    
    def apercu_grande_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 600px; border-radius: 12px;"/>',
                obj.image.url
            )
        return "Pas d'image"
    apercu_grande_image.short_description = "Aperçu de l'image"
    
    def type_badge(self, obj):
        colors = {
            'vente_flash': '#ef4444',
            'reduction': '#f59e0b',
            'nouveaute': '#10b981',
            'edition_limitee': '#8b5cf6'
        }
        color = colors.get(obj.type_promotion, '#6b7280')
        
        return format_html(
            '<span style="background: {}; color: white; padding: 5px 12px; border-radius: 12px; font-size: 11px; font-weight: 600;">{}</span>',
            color,
            obj.get_badge_text()
        )
    type_badge.short_description = "Type"
    
    def reduction_badge(self, obj):
        if obj.pourcentage_reduction:
            return format_html(
                '<span style="background: #ef4444; color: white; padding: 5px 12px; border-radius: 12px; font-weight: 700;">-{}%</span>',
                obj.pourcentage_reduction
            )
        return "-"
    reduction_badge.short_description = "Réduction"
    
    def periode(self, obj):
        return format_html(
            '<div style="font-size: 12px; line-height: 1.5;">'
            '<strong>Début:</strong> {}<br>'
            '<strong>Fin:</strong> {}'
            '</div>',
            obj.date_debut.strftime('%d/%m/%Y %H:%M'),
            obj.date_fin.strftime('%d/%m/%Y %H:%M')
        )
    periode.short_description = "Période"
    
    def temps_restant_display(self, obj):
        if obj.est_active():
            jours = obj.temps_restant()
            if jours > 0:
                return format_html(
                    '<span style="color: #10b981; font-weight: 600;">Encore {} jour(s)</span>',
                    jours
                )
            return format_html('<span style="color: #f59e0b;">Se termine aujourd\'hui</span>')
        return format_html('<span style="color: #6b7280;">Non active</span>')
    temps_restant_display.short_description = "Temps restant"


# Personnalisation de l'admin
admin.site.site_header = "O'watch Administration"
admin.site.site_title = "O'watch Admin"
admin.site.index_title = "Gestion de la boutique"