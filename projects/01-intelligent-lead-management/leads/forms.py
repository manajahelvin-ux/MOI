from django import forms

from .models import Prospect, Relance


class ProspectForm(forms.ModelForm):
    """Étape 1 — coordonnées + besoin."""

    class Meta:
        model = Prospect
        fields = ["nom", "email", "telephone", "entreprise", "secteur", "besoin"]
        widgets = {
            "nom": forms.TextInput(attrs={"class": "form-control", "placeholder": "Votre nom complet"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "vous@entreprise.com"}),
            "telephone": forms.TextInput(attrs={"class": "form-control", "placeholder": "+261 34 00 000 00"}),
            "entreprise": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nom de votre entreprise"}),
            "secteur": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ex. e-commerce, agence marketing, commerce de gros…"}),
            "besoin": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Décrivez votre besoin : quel problème souhaitez-vous résoudre ?"}),
        }


class QualificationForm(forms.ModelForm):
    """Étape 2 — questions de qualification (budget, délai, taille)."""

    class Meta:
        model = Prospect
        fields = ["budget", "delai", "taille"]
        widgets = {
            "budget": forms.Select(attrs={"class": "form-select"}),
            "delai": forms.Select(attrs={"class": "form-select"}),
            "taille": forms.Select(attrs={"class": "form-select"}),
        }


class RelanceForm(forms.ModelForm):
    class Meta:
        model = Relance
        fields = ["date_prevue", "canal", "notes"]
        widgets = {
            "date_prevue": forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
            "canal": forms.Select(attrs={"class": "form-select"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Objet de la relance, points à aborder…"}),
        }


class StatutForm(forms.ModelForm):
    class Meta:
        model = Prospect
        fields = ["statut", "commercial", "date_relance"]
        widgets = {
            "statut": forms.Select(attrs={"class": "form-select"}),
            "commercial": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nom du commercial assigné"}),
            "date_relance": forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
        }
