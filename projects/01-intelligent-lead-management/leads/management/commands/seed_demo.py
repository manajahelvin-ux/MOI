"""Charge des données démo réalistes (6 prospects + relances).

Usage : python manage.py seed_demo
Idempotent : supprime les prospects marqués [DEMO] avant de recréer.
"""
from datetime import timedelta

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from leads import agent
from leads.models import Prospect, Relance

DEMO = [
    {
        "nom": "Sarah Rakoto", "email": "sarah@agence-plus.mg", "telephone": "+261 34 12 345 67",
        "entreprise": "Agence Plus", "secteur": "Agence marketing — Antananarivo",
        "besoin": "Nos prospects arrivent par WhatsApp et formulaire mais nous les traitons à la main avec des retards. Nous voulons automatiser la qualification et les relances pour ne plus perdre de leads.",
        "budget": "1500_5000", "delai": "1_mois", "taille": "11_50", "statut": "qualifie",
    },
    {
        "nom": "Jean Dupont", "email": "jean@ecommerce-fr.fr", "telephone": "+33 6 12 34 56 78",
        "entreprise": "E-commerce FR", "secteur": "E-commerce — France",
        "besoin": "Beaucoup de demandes de support répétitives par email. Nous cherchons un assistant qui classe et résume les emails pour que l'équipe se concentre sur les cas complexes.",
        "budget": "500_1500", "delai": "3_mois", "taille": "51_200", "statut": "contacte",
    },
    {
        "nom": "Mamy Rabe", "email": "mamy@grossiste-mg.mg", "telephone": "+261 32 98 76 54",
        "entreprise": "Grossiste Mamy", "secteur": "Commerce de gros — Madagascar",
        "besoin": "Nous suivons les stocks et les ventes sur papier. Nous voulons un outil simple pour gérer les produits, les entrées/sorties et voir les marges chaque semaine.",
        "budget": "moins_500", "delai": "flexible", "taille": "1_10", "statut": "nouveau",
    },
    {
        "nom": "Claire Martin", "email": "claire@cabinet-conseil.be", "telephone": "+32 4 123 45 67",
        "entreprise": "Cabinet Martin Conseil", "secteur": "Cabinet de conseil — Belgique",
        "besoin": "Nos consultants passent trop de temps à trier les emails clients et à chercher dans les documents. Nous voulons un assistant documentaire sécurisé avec validation humaine avant envoi.",
        "budget": "plus_5000", "delai": "urgent", "taille": "plus_200", "statut": "rendez_vous",
    },
    {
        "nom": "Toky Andry", "email": "toky@immo-tana.mg", "telephone": "+261 34 55 66 77",
        "entreprise": "Immo Tana", "secteur": "Agence immobilière — Antananarivo",
        "besoin": "Nous recevons des dizaines de demandes par jour pour les mêmes biens. Nous voulons qualifier automatiquement les acheteurs sérieux avant de les transmettre aux agents.",
        "budget": "500_1500", "delai": "1_mois", "taille": "11_50", "statut": "qualifie",
    },
    {
        "nom": "Paul Bernard", "email": "paul@formation-pro.fr", "telephone": "+33 1 23 45 67 89",
        "entreprise": "Formation Pro", "secteur": "Organisme de formation — France",
        "besoin": "Les inscriptions arrivent par plusieurs canaux et les questions fréquentes nous prennent beaucoup de temps. Nous cherchons à automatiser les réponses courantes.",
        "budget": "inconnu", "delai": "inconnu", "taille": "inconnu", "statut": "nouveau",
    },
]


class Command(BaseCommand):
    help = "Charge 6 prospects démo + relances (idempotent)."

    def handle(self, *args, **options):
        Prospect.objects.filter(nom__startswith="[DEMO]").delete()
        maintenant = timezone.now()
        for i, donnees in enumerate(DEMO):
            prospect = Prospect.objects.create(
                source="import",
                commercial=getattr(settings, "COMMERCIAL_NOM", "Commercial"),
                **donnees,
            )
            prospect.nom = f"[DEMO] {prospect.nom}"
            agent.analyser_prospect(prospect)
            prospect.save()
            # Relance : 1 en retard (démo), 1 à venir, selon le prospect
            if i in (0, 3):
                Relance.objects.create(
                    prospect=prospect,
                    date_prevue=maintenant - timedelta(days=1),
                    canal="email",
                    notes="Relance démo en retard — à traiter en priorité.",
                )
            if i in (0, 1, 4):
                Relance.objects.create(
                    prospect=prospect,
                    date_prevue=maintenant + timedelta(days=2 + i),
                    canal="telephone" if i == 1 else "email",
                    notes="Appel de découverte 30 min — préparer démo ciblée.",
                )
            self.stdout.write(f"  ✓ {prospect.nom} — score {prospect.score}/100 ({prospect.get_priorite_display()})")
        self.stdout.write(self.style.SUCCESS("Données démo chargées. Ouvrez /crm/ pour voir le tableau de bord."))
