from django import forms
from .models import Adherent, Cotisation, TypeCotisation

class AdherentForm(forms.ModelForm):
    class Meta:
        model = Adherent
        fields = ['nom', 'prenom', 'date_naissance', 'numero_securite_sociale', 'email', 'telephone']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_securite_sociale': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
        }

class CotisationForm(forms.ModelForm):
    class Meta:
        model = Cotisation
        fields = ['adherent', 'type_cotisation', 'montant', 'date_versement', 'date_echeance', 'statut', 'notes']
        widgets = {
            'adherent': forms.Select(attrs={'class': 'form-control'}),
            'type_cotisation': forms.Select(attrs={'class': 'form-control'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'date_versement': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'date_echeance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }