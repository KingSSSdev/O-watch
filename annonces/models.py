from django.db import models

# Create your models here.

class imageHero(models.Model):
    titre_imageHero = models.CharField(max_length=200,help_text="Titre de l'image")
    image = models.ImageField(upload_to='images/', help_text="Image à afficher")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    position = models.IntegerField(
        choices=[
            (1, 'Position 1 - Centre'),
            (2, 'Position 2 - Haut droite'),
            (3, 'Position 3 - Bas droite')
        ],
        unique=True, help_text="Position dans le carousel (1=centre, 2=haut, 3=bas)"
    )
    def noMoreImageHero(self):
        if imageHero.objects.count() >= 3:
            raise ValueError("Vous ne pouvez pas ajouter plus de 3 images à la section Hero.")
    def save(self, *args, **kwargs):
        self.noMoreImageHero()
        super().save(*args, **kwargs)

    def __str__(self):
        return  f"{self.titre_imageHero} - Position {self.position}"