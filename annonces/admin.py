from django.contrib import admin
from .models import imageHero

@admin.register(imageHero)
class imageHeroAdmin(admin.ModelAdmin):
    list_display = ['titre_imageHero', 'position', 'get_position_name', 'created_at']
    list_filter = ['position', 'created_at']
    ordering = ['position']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Image', {
            'fields': ('titre_imageHero', 'image', 'position')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_position_name(self, obj):
        positions = {1: "Position 1 - Centre", 2: "Position 2 - Haut droite", 3: "Position 3 - Bas droite"}
        return positions.get(obj.position, "Inconnu")
    get_position_name.short_description = "Position"
    
    def has_add_permission(self, request):
        # Bloquer l'ajout si on a déjà 3 images
        if imageHero.objects.count() >= 3:
            return False
        return super().has_add_permission(request)

