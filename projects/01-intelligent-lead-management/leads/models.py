"""Modèles CRM — Intelligent Lead Management.

Prospect : un contact qualifié par l'agent IA.
Relance : un suivi planifié par le commercial.
NotificationLog : trace de chaque notification envoyée (email / webhook n8n).
"""
from django.db import models
from django.utils import timezone


class Prospect(models.Model):
    STATUT_CHOICES = [
        ("nouveau", "Nouveau"),
        ("qualifie", "Qualifié"),
        ("contacte", "Contacté"),
        ("rendez_vous", "Rendez-vous"),
        ("gagne", "Gagné"),
        ("perdu", "Perdu"),
    ]
    BUDGET_CHOICES = [
        ("inconnu", "Non défini"),
        ("moins_500", "Moins de 500 $"),
        ("500_1500", "500 – 1 500 $"),
        ("1500_5000", "1 500 – 5 000 $"),
        ("plus_5000", "Plus de 5 000 $"),
    ]
    DELAI_CHOICES = [
        ("inconnu", "Non défini"),
        ("urgent", "Urgent (< 2 semaines)"),
        ("1_mois", "1 mois"),
        ("3_mois", "3 mois"),
        ("flexible", "Flexible"),
    ]
    TAILLE_CHOICES = [
        ("inconnu", "Non définie"),
        ("1_10", "1 – 10 personnes"),
        ("11_50", "11 – 50 personnes"),
        ("51_200", "51 – 200 personnes"),
        ("plus_200", "Plus de 200 personnes"),
    ]
    SOURCE_CHOICES = [
        ("formulaire", "Formulaire web"),
        ("conversationnel", "Page conversationnelle"),
        ("import", "Import"),
        ("autre", "Autre"),
    ]
    PRIORITE_CHOICES = [
        ("chaud", "🔥 Chaud"),
        ("tiede", "🟡 Tiède"),
        ("froid", "🔵 Froid"),
    ]

    nom = models.CharField("Nom", max_length=120)
    email = models.EmailField("Email")
    telephone = models.CharField("Téléphone", max_length=40, blank=True)
    entreprise = models.CharField("Entreprise", max_length=160, blank=True)
    secteur = models.CharField("Secteur", max_length=120, blank=True)
    besoin = models.TextField("Besoin exprimé")
    budget = models.CharField("Budget", max_length=20, choices=BUDGET_CHOICES, default="inconnu")
    delai = models.CharField("Délai souhaité", max_length=20, choices=DELAI_CHOICES, default="inconnu")
    taille = models.CharField("Taille de l'entreprise", max_length=20, choices=TAILLE_CHOICES, default="inconnu")
    source = models.CharField("Source", max_length=30, choices=SOURCE_CHOICES, default="formulaire")

    statut = models.CharField("Statut", max_length=20, choices=STATUT_CHOICES, default="nouveau")
    score = models.PositiveSmallIntegerField("Score IA (0-100)", default=0)
    priorite = models.CharField("Priorité", max_length=10, choices=PRIORITE_CHOICES, default="froid")
    resume_ia = models.TextField("Résumé IA", blank=True)
    prochaine_action = models.TextField("Prochaine action recommandée", blank=True)
    commercial = models.CharField("Commercial assigné", max_length=120, blank=True)
    date_relance = models.DateTimeField("Date de relance", null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-score", "-created_at"]
        verbose_name = "Prospect"
        verbose_name_plural = "Prospects"

    def __str__(self):
        return f"{self.nom} — {self.entreprise or self.email}"

    def calculer_score(self):
        """Score déterministe 0-100 (transparent, testable).

        Budget (30) + Délai (25) + Taille (20) + Besoin détaillé (15)
        + Coordonnées complètes (10). Voir leads/agent.py pour le détail.
        """
        score = 0
        points_budget = {"plus_5000": 30, "1500_5000": 24, "500_1500": 16, "moins_500": 8, "inconnu": 0}
        points_delai = {"urgent": 25, "1_mois": 20, "3_mois": 12, "flexible": 6, "inconnu": 0}
        points_taille = {"plus_200": 20, "51_200": 16, "11_50": 12, "1_10": 6, "inconnu": 0}
        score += points_budget.get(self.budget, 0)
        score += points_delai.get(self.delai, 0)
        score += points_taille.get(self.taille, 0)
        longueur_besoin = len((self.besoin or "").strip())
        if longueur_besoin >= 120:
            score += 15
        elif longueur_besoin >= 40:
            score += 10
        elif longueur_besoin > 0:
            score += 5
        if self.email and self.telephone:
            score += 10
        elif self.email or self.telephone:
            score += 5
        return max(0, min(100, score))

    def calculer_priorite(self, score=None):
        score = self.score if score is None else score
        if score >= 70:
            return "chaud"
        if score >= 40:
            return "tiede"
        return "froid"

    def actualiser_score(self):
        self.score = self.calculer_score()
        self.priorite = self.calculer_priorite(self.score)
        return self.score


class Relance(models.Model):
    CANAL_CHOICES = [
        ("email", "Email"),
        ("telephone", "Téléphone"),
        ("whatsapp", "WhatsApp"),
        ("reunion", "Réunion"),
    ]
    STATUT_CHOICES = [
        ("a_faire", "À faire"),
        ("faite", "Faite"),
        ("reportee", "Reportée"),
    ]

    prospect = models.ForeignKey(Prospect, on_delete=models.CASCADE, related_name="relances", verbose_name="Prospect")
    date_prevue = models.DateTimeField("Date prévue")
    canal = models.CharField("Canal", max_length=20, choices=CANAL_CHOICES, default="email")
    statut = models.CharField("Statut", max_length=20, choices=STATUT_CHOICES, default="a_faire")
    notes = models.TextField("Notes", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date_prevue"]
        verbose_name = "Relance"
        verbose_name_plural = "Relances"

    def __str__(self):
        return f"Relance {self.prospect.nom} — {self.date_prevue:%d/%m/%Y}"

    @property
    def en_retard(self):
        return self.statut == "a_faire" and self.date_prevue < timezone.now()


class NotificationLog(models.Model):
    CANAL_CHOICES = [
        ("email", "Email"),
        ("webhook_n8n", "Webhook n8n"),
        ("console", "Console (démo)"),
    ]
    STATUT_CHOICES = [
        ("envoyee", "Envoyée"),
        ("echouee", "Échouée"),
        ("simulee", "Simulée (démo)"),
    ]

    prospect = models.ForeignKey(Prospect, on_delete=models.CASCADE, related_name="notifications", verbose_name="Prospect")
    canal = models.CharField("Canal", max_length=20, choices=CANAL_CHOICES)
    destinataire = models.CharField("Destinataire", max_length=200)
    sujet = models.CharField("Sujet", max_length=300)
    corps = models.TextField("Corps")
    statut = models.CharField("Statut", max_length=20, choices=STATUT_CHOICES, default="simulee")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Notification"
        verbose_name_plural = "Notifications"

    def __str__(self):
        return f"{self.canal} → {self.destinataire} ({self.statut})"
