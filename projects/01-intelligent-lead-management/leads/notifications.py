"""Notifications — email commercial + webhook n8n.

En développement, l'email part dans le backend console (visible dans le
terminal) et le webhook est simulé si N8N_WEBHOOK_URL est vide. Chaque
envoi est tracé dans NotificationLog.

En production : configurer un vrai SMTP et l'URL du webhook n8n.
Rappel skill : en production, valider humainement les envois sensibles
avant automatisation complète.
"""
import json
import logging
import urllib.request

from django.conf import settings
from django.core.mail import send_mail

from .models import NotificationLog

logger = logging.getLogger(__name__)


def _payload_prospect(prospect):
    return {
        "id": prospect.pk,
        "nom": prospect.nom,
        "email": prospect.email,
        "telephone": prospect.telephone,
        "entreprise": prospect.entreprise,
        "secteur": prospect.secteur,
        "besoin": prospect.besoin,
        "budget": prospect.budget,
        "budget_libelle": prospect.get_budget_display(),
        "delai": prospect.delai,
        "taille": prospect.taille,
        "source": prospect.source,
        "statut": prospect.statut,
        "score": prospect.score,
        "priorite": prospect.priorite,
        "resume_ia": prospect.resume_ia,
        "prochaine_action": prospect.prochaine_action,
        "commercial": prospect.commercial,
        "date_relance": prospect.date_relance.isoformat() if prospect.date_relance else None,
        "url_crm": f"/prospects/{prospect.pk}/",
    }


def _envoyer_email(destinataire, sujet, corps, prospect):
    try:
        send_mail(sujet, corps, settings.DEFAULT_FROM_EMAIL, [destinataire], fail_silently=False)
        statut = "envoyee"
    except Exception as exc:  # noqa: BLE001
        logger.warning("Échec email vers %s : %s", destinataire, exc)
        statut = "echouee"
    NotificationLog.objects.create(
        prospect=prospect, canal="email", destinataire=destinataire,
        sujet=sujet, corps=corps, statut=statut,
    )
    return statut


def _poster_webhook(payload, prospect):
    url = getattr(settings, "N8N_WEBHOOK_URL", "")
    if not url:
        NotificationLog.objects.create(
            prospect=prospect, canal="webhook_n8n", destinataire="(non configuré)",
            sujet="Webhook n8n — prospect qualifié",
            corps=json.dumps(payload, ensure_ascii=False, indent=2),
            statut="simulee",
        )
        return "simulee"
    try:
        requete = urllib.request.Request(
            url,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(requete, timeout=10) as reponse:
            reponse.read()
        statut = "envoyee"
    except Exception as exc:  # noqa: BLE001
        logger.warning("Échec webhook n8n : %s", exc)
        statut = "echouee"
    NotificationLog.objects.create(
        prospect=prospect, canal="webhook_n8n", destinataire=url,
        sujet="Webhook n8n — prospect qualifié",
        corps=json.dumps(payload, ensure_ascii=False, indent=2),
        statut=statut,
    )
    return statut


def notifier_commercial(prospect):
    """Notifie le commercial (email + webhook n8n) d'un nouveau prospect."""
    commercial_email = getattr(settings, "COMMERCIAL_EMAIL", "commercial@entreprise-exemple.com")
    sujet = f"[Nouveau prospect {prospect.get_priorite_display()}] {prospect.nom} — {prospect.entreprise or prospect.email} (score {prospect.score}/100)"
    corps = (
        f"Bonjour,\n\n"
        f"Un nouveau prospect vient d'être qualifié par l'agent IA.\n\n"
        f"Nom : {prospect.nom}\nEntreprise : {prospect.entreprise or '—'}\n"
        f"Email : {prospect.email}\nTéléphone : {prospect.telephone or '—'}\n"
        f"Secteur : {prospect.secteur or '—'}\nBesoin : {prospect.besoin}\n"
        f"Budget : {prospect.get_budget_display()} | Délai : {prospect.get_delai_display()}\n"
        f"Score : {prospect.score}/100 ({prospect.get_priorite_display()})\n\n"
        f"Résumé IA : {prospect.resume_ia}\n"
        f"Prochaine action : {prospect.prochaine_action}\n\n"
        f"Fiche CRM : /prospects/{prospect.pk}/\n"
        f"— Agent IA Intelligent Lead Management"
    )
    statut_email = _envoyer_email(commercial_email, sujet, corps, prospect)
    statut_webhook = _poster_webhook(_payload_prospect(prospect), prospect)
    return {"email": statut_email, "webhook": statut_webhook}


def notifier_prospect_merci(prospect):
    """Email de confirmation envoyé au prospect (démo : backend console)."""
    sujet = "Merci pour votre demande — nous revenons vers vous très vite"
    corps = (
        f"Bonjour {prospect.nom},\n\n"
        f"Merci pour votre demande concernant : {prospect.besoin[:200]}.\n\n"
        f"Votre demande a bien été enregistrée et analysée. Un commercial vous recontactera "
        f"selon la priorité de votre dossier. En attendant, vous pouvez préparer vos questions.\n\n"
        f"— L'équipe"
    )
    return _envoyer_email(prospect.email, sujet, corps, prospect)
