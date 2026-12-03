"""Tests — Intelligent Lead Management (lancer : python manage.py test)."""
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Prospect, Relance


def fabriquer_prospect(**kwargs):
    valeurs = {
        "nom": "Test Prospect",
        "email": "test@entreprise.com",
        "telephone": "+261 34 00 000 00",
        "entreprise": "Entreprise Test",
        "besoin": "Nous voulons automatiser la qualification de nos prospects et suivre les relances sans perdre de leads importants.",
        "budget": "1500_5000",
        "delai": "1_mois",
        "taille": "11_50",
    }
    valeurs.update(kwargs)
    return Prospect(**valeurs)


class TestScore(TestCase):
    def test_score_chaud(self):
        prospect = fabriquer_prospect(budget="plus_5000", delai="urgent", taille="plus_200")
        score = prospect.calculer_score()
        self.assertGreaterEqual(score, 70)
        self.assertEqual(prospect.calculer_priorite(score), "chaud")

    def test_score_froid(self):
        prospect = fabriquer_prospect(budget="inconnu", delai="inconnu", taille="inconnu", besoin="Salut", telephone="")
        score = prospect.calculer_score()
        self.assertLess(score, 40)
        self.assertEqual(prospect.calculer_priorite(score), "froid")

    def test_score_borne_0_100(self):
        prospect = fabriquer_prospect(budget="plus_5000", delai="urgent", taille="plus_200")
        self.assertLessEqual(prospect.calculer_score(), 100)


class TestParcours(TestCase):
    def test_accueil_et_dashboard_accessibles(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)

    def test_qualification_cree_prospect_et_notifie(self):
        # Étape 1
        reponse1 = self.client.post(reverse("qualify"), {
            "nom": "Aina R.", "email": "aina@exemple.mg", "telephone": "+261 34 11 22 33",
            "entreprise": "SARL Aina", "secteur": "E-commerce",
            "besoin": "Nous perdons des prospects car les relances sont manuelles. Nous voulons automatiser la qualification et le suivi.",
        })
        self.assertEqual(reponse1.status_code, 302)
        # Étape 2
        reponse2 = self.client.post(reverse("qualify") + "?etape=2", {
            "budget": "1500_5000", "delai": "1_mois", "taille": "11_50",
        })
        self.assertEqual(reponse2.status_code, 302)
        prospect = Prospect.objects.get(email="aina@exemple.mg")
        self.assertGreater(prospect.score, 0)
        self.assertTrue(prospect.resume_ia)
        self.assertTrue(prospect.prochaine_action)
        self.assertTrue(prospect.notifications.exists())

    def test_webhook_n8n_cree_prospect(self):
        import json
        reponse = self.client.post(
            reverse("webhook_prospect"),
            data=json.dumps({"nom": "Webhook Test", "email": "hook@exemple.com", "besoin": "Automatiser les relances prospects pour notre agence marketing à Antananarivo."}),
            content_type="application/json",
        )
        self.assertEqual(reponse.status_code, 201)
        self.assertTrue(Prospect.objects.filter(email="hook@exemple.com").exists())

    def test_webhook_rejette_donnees_incompletes(self):
        import json
        reponse = self.client.post(
            reverse("webhook_prospect"),
            data=json.dumps({"nom": "Sans email"}),
            content_type="application/json",
        )
        self.assertEqual(reponse.status_code, 400)


class TestRelances(TestCase):
    def test_relance_en_retard(self):
        prospect = Prospect.objects.create(
            nom="Retard Test", email="retard@exemple.com", besoin="Besoin de test pour la relance en retard.",
        )
        relance = Relance.objects.create(
            prospect=prospect, date_prevue=timezone.now() - timedelta(days=1), statut="a_faire",
        )
        self.assertTrue(relance.en_retard)
        relance.statut = "faite"
        self.assertFalse(relance.en_retard)
