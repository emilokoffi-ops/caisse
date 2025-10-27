from django.db import models
from django.utils import timezone

class Adherent(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    numero_securite_sociale = models.CharField(max_length=15, unique=True, help_text="Numéro de sécurité sociale unique")
    date_adhesion = models.DateField(auto_now_add=True)
    email = models.EmailField(blank=True)
    telephone = models.CharField(max_length=15, blank=True)
    
    def __str__(self):
        return f'{self.prenom} {self.nom}'
    
    class Meta:
        verbose_name = "Adherent"
        ordering = ['nom', 'prenom']

class TypeCotisation(models.Model):
    nom = models.CharField(max_length=100)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return f'{self.nom} - {self.montant}€'

class Cotisation(models.Model):
    STATUT_CHOICES = [
        ('paye', 'Payé'),
        ('en_attente', 'En attente'),
        ('impaye', 'Impayé'),
    ]
    
    adherent = models.ForeignKey(Adherent, on_delete=models.CASCADE, related_name='cotisations')
    type_cotisation = models.ForeignKey(TypeCotisation, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_versement = models.DateField(default=timezone.now)
    date_echeance = models.DateField(default=timezone.now)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f'Cotisation de {self.montant}€ pour {self.adherent} le {self.date_versement}'
    
    class Meta:
        ordering = ['-date_versement']