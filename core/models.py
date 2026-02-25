from django.db import models

class Membre(models.Model):
    # Identifiants
    id_membre = models.AutoField(primary_key=True)
    
    # Informations Personnelles
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    sexe = models.CharField(max_length=20, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)
    image = models.TextField(null=True, blank=True)
    disponibilite = models.BooleanField(default=True)

    # Formation et Profession
    occupation = models.CharField(max_length=50, blank=True)
    niveau_etude = models.CharField(max_length=100, blank=True)
    ecole = models.CharField(max_length=150, blank=True)
    entreprise_actuelle = models.CharField(max_length=150, blank=True)
    fonction = models.CharField(max_length=150, blank=True)

    # Liens Sociaux
    portfolio_link = models.URLField(blank=True, null=True)
    linkedin_link = models.URLField(blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    gitlab_link = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name = "Membre"

    def __str__(self):
        return f"{self.nom} {self.prenom}"