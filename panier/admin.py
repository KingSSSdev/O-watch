from django.contrib import admin
from .models import Panier, LignePanier

class LignePanierInline(admin.TabularInline):
    model = LignePanier
    extra = 0
    readonly_fields = ['date_ajout']

@admin.register(Panier)
class PanierAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'session_key', 'get_nombre_articles', 'get_total', 'date_creation']
    list_filter = ['date_creation']
    search_fields = ['user__username', 'session_key']
    inlines = [LignePanierInline]
    
    def get_nombre_articles(self, obj):
        return obj.get_nombre_articles()
    get_nombre_articles.short_description = "Nombre d'articles"
    
    def get_total(self, obj):
        return f"{obj.get_total()}€"
    get_total.short_description = "Total"

@admin.register(LignePanier)
class LignePanierAdmin(admin.ModelAdmin):
    list_display = ['panier', 'montre', 'quantite', 'get_total', 'date_ajout']
    list_filter = ['date_ajout']
    
    def get_total(self, obj):
        return f"{obj.get_total()}€"
    get_total.short_description = "Total"