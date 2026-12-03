"""Agent IA de qualification — Intelligent Lead Management.

Deux modes :
1. Règles déterministes (défaut, sans clé API) : score transparent + résumé
   généré par gabarits. Testable, reproductible, aucun coût.
2. LLM via OpenRouter (si OPENROUTER_API_KEY définie) : résumé et prochaine
   action générés par le modèle, avec repli automatique sur les règles en cas
   d'erreur. Température basse (0,2) pour un usage métier.

Le score reste toujours calculé par les règles (Prospect.calculer_score)
pour garantir la transparence commerciale, même en mode LLM.
"""
import json
import logging
import urllib.request

from django.conf import settings

logger = logging.getLogger(__name__)

QUESTIONS_QUALIFICATION = [
    {
        "cle": "besoin",
        "question": "Décrivez votre besoin en quelques phrases : quel problème souhaitez-vous résoudre ?",
        "aide": "Plus vous êtes précis, plus notre analyse sera pertinente.",
    },
    {
        "cle": "budget",
        "question": "Quel budget envisagez-vous pour ce projet ?",
        "aide": "Fourchette indicative, pour orienter la proposition.",
    },
    {
        "cle": "delai",
        "question": "Sous quel délai souhaitez-vous démarrer ?",
        "aide": "Cela nous aide à planifier la disponibilité.",
    },
    {
        "cle": "taille",
        "question": "Quelle est la taille de votre entreprise ?",
        "aide": "Pour adapter la solution à votre organisation.",
    },
]

SYSTEM_PROMPT = (
    "Tu es un assistant commercial expert en qualification de prospects B2B. "
    "Tu analyses un prospect (besoin, budget, délai, taille) et tu produis : "
    "1) un résumé clair en 2-3 phrases, 2) une prochaine action concrète pour le commercial. "
    "Réponds uniquement en JSON valide : {\"resume\": \"...\", \"prochaine_action\": \"...\"}. "
    "Ne jamais inventer d'information. Si une donnée manque, signale-la dans la prochaine action."
)


def generer_resume_regles(prospect):
    """Résumé et prochaine action par gabarits (mode déterministe)."""
    entreprise = prospect.entreprise or "l'entreprise"
    secteur = f" ({prospect.secteur})" if prospect.secteur else ""
    budget_libelle = prospect.get_budget_display()
    delai_libelle = prospect.get_delai_display()
    resume = (
        f"{prospect.nom} ({entreprise}{secteur}) souhaite : {prospect.besoin.strip()[:220]}. "
        f"Budget : {budget_libelle}. Délai : {delai_libelle}. "
        f"Score de qualification : {prospect.score}/100 ({prospect.get_priorite_display()})."
    )
    if prospect.priorite == "chaud":
        action = (
            "Contacter sous 24 h : proposer un appel de découverte de 30 min, "
            "préparer une démo ciblée sur le besoin exprimé et un devis dans la fourchette budget."
        )
    elif prospect.priorite == "tiede":
        action = (
            "Envoyer une réponse personnalisée sous 48 h avec une étude de cas proche, "
            "puis planifier une relance à 7 jours si pas de réponse."
        )
    else:
        action = (
            "Envoyer un email de remerciement + documentation utile, "
            "et planifier une relance douce à 14 jours. Ne pas prioriser sur les prospects chauds."
        )
    return resume, action


def _appeler_llm(prospect):
    """Appel OpenRouter (Chat Completions). Retourne (resume, action) ou None."""
    cle = getattr(settings, "OPENROUTER_API_KEY", "")
    if not cle:
        return None
    modele = getattr(settings, "OPENROUTER_MODEL", "openai/gpt-4o-mini")
    payload = {
        "model": modele,
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"Nom : {prospect.nom}\nEntreprise : {prospect.entreprise or '—'}\n"
                    f"Secteur : {prospect.secteur or '—'}\nBesoin : {prospect.besoin}\n"
                    f"Budget : {prospect.get_budget_display()}\nDélai : {prospect.get_delai_display()}\n"
                    f"Taille : {prospect.get_taille_display()}\nScore règles : {prospect.score}/100"
                ),
            },
        ],
    }
    try:
        requete = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {cle}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/manajahelvin-ux/MOI",
                "X-Title": "Intelligent Lead Management",
            },
            method="POST",
        )
        with urllib.request.urlopen(requete, timeout=20) as reponse:
            donnees = json.loads(reponse.read().decode("utf-8"))
        contenu = donnees["choices"][0]["message"]["content"].strip()
        # Extraire le JSON même si le modèle ajoute du texte autour.
        debut = contenu.find("{")
        fin = contenu.rfind("}") + 1
        if debut == -1 or fin == 0:
            return None
        analyse = json.loads(contenu[debut:fin])
        resume = str(analyse.get("resume", "")).strip()
        action = str(analyse.get("prochaine_action", "")).strip()
        if not resume or not action:
            return None
        return resume, action
    except Exception as exc:  # noqa: BLE001 — repli règles obligatoire
        logger.warning("Échec LLM OpenRouter, repli sur les règles : %s", exc)
        return None


def analyser_prospect(prospect):
    """Analyse complète : score + priorité + résumé + prochaine action.

    Met à jour prospect.score, prospect.priorite, prospect.resume_ia,
    prospect.prochaine_action. Retourne un dict décrivant le mode utilisé.
    """
    prospect.actualiser_score()
    resultat_llm = _appeler_llm(prospect)
    if resultat_llm:
        prospect.resume_ia, prospect.prochaine_action = resultat_llm
        mode = "llm"
    else:
        prospect.resume_ia, prospect.prochaine_action = generer_resume_regles(prospect)
        mode = "regles"
    return {
        "score": prospect.score,
        "priorite": prospect.priorite,
        "mode": mode,
        "resume": prospect.resume_ia,
        "prochaine_action": prospect.prochaine_action,
    }
