# Architecture — Intelligent Lead Management

## Schéma logique

```
┌─────────────────┐     POST formulaire      ┌──────────────────┐
│  Prospect       │ ───────────────────────▶ │  Django (CRM)    │
│  (visiteur web) │                          │  /qualification/ │
└─────────────────┘                          └────────┬─────────┘
                                                      │ analyse IA
                                                      │ (règles / LLM)
                                                      ▼
┌─────────────────┐     POST JSON            ┌──────────────────┐
│  n8n            │ ───────────────────────▶ │  Django          │
│  (automation)   │                          │  /webhook/       │
│                 │                          │  prospect/       │
└────────┬────────┘                          └────────┬─────────┘
         │                                           │ crée Prospect
         │                                           ▼
         │                              ┌──────────────────────────┐
         │                              │  Prospect (score,        │
         │                              │  priorité, résumé IA)    │
         │                              └────────┬─────────────────┘
         │                                       │ notifier_commercial()
         │                                       ▼
         │                              ┌──────────────────────────┐
         └─────────────────────────────▶│  Email commercial        │
            N8N_WEBHOOK_URL (optionnel) │  + Webhook n8n           │
                                        │  + Email merci prospect  │
                                        └────────┬─────────────────┘
                                                 ▼
                                        ┌──────────────────────────┐
                                        │  CRM : dashboard, fiche, │
                                        │  relances, notifications │
                                        └──────────────────────────┘
```

## Flux détaillé

### Parcours web (principal)
1. `GET /` → formulaire étape 1 (coordonnées + besoin).
2. `POST /qualification/` (étape 1) → données en session → `GET /qualification/?etape=2`.
3. `POST /qualification/?etape=2` (budget, délai, taille) → création `Prospect` → `agent.analyser_prospect()` → `notifications.notifier_commercial()` + `notifier_prospect_merci()` → `GET /merci/<id>/`.
4. Commercial : `GET /crm/` (dashboard + filtres) → `GET /prospects/<id>/` (fiche, statut, relances) → `GET /relances/` (suivi).

### Parcours n8n → Django
1. Source externe → `POST n8n /webhook/lead-qualification`.
2. n8n → `POST Django /webhook/prospect/` (JSON) → création + analyse + notification.
3. Réponse JSON `{id, score, priorite, url_crm}` → n8n branche Slack (alerte si chaud) + Google Sheets (journal).

### Parcours Django → n8n (optionnel)
Si `N8N_WEBHOOK_URL` est définie, Django pousse chaque prospect qualifié vers n8n (même payload). Utile pour brancher Gmail/Slack/Sheets en aval sans passer par le nœud HTTP.

## Modèle de données

- **Prospect** : coordonnées, besoin, budget/délai/taille, source, statut (6 valeurs), score 0-100, priorité (chaud/tiède/froid), résumé IA, prochaine action, commercial, date de relance, timestamps.
- **Relance** : prospect (FK), date prévue, canal (email/téléphone/WhatsApp/réunion), statut (à faire/faite/reportée), notes. Propriété `en_retard`.
- **NotificationLog** : prospect (FK), canal (email/webhook/console), destinataire, sujet, corps, statut (envoyée/échouée/simulée), timestamp.

## Scoring (transparent)

| Critère | Points |
|---|---|
| Budget | >5 000 $ : 30 · 1 500-5 000 $ : 24 · 500-1 500 $ : 16 · <500 $ : 8 · inconnu : 0 |
| Délai | urgent : 25 · 1 mois : 20 · 3 mois : 12 · flexible : 6 · inconnu : 0 |
| Taille | >200 : 20 · 51-200 : 16 · 11-50 : 12 · 1-10 : 6 · inconnue : 0 |
| Besoin | ≥120 car. : 15 · ≥40 car. : 10 · >0 : 5 |
| Coordonnées | email + tél. : 10 · un seul : 5 |

**Priorité :** ≥70 🔥 Chaud · ≥40 🟡 Tiède · <40 🔵 Froid. Le score est toujours calculé par les règles, même en mode LLM (transparence commerciale).

## Sécurité

- Validation serveur systématique (formulaires Django, ORM uniquement — jamais de SQL brut avec données utilisateur).
- CSRF activé sur les formulaires web. Webhook `csrf_exempt` (démo) — **à protéger en production** par token partagé + HTTPS.
- Secrets en variables d'environnement (`.env` non commité). `SECRET_KEY` à régénérer en production.
- `DEBUG=False` + `check --deploy` + HTTPS + cookies Secure en production (voir FICHE_TECHNIQUE).
- Aucun secret dans les logs. Emails sensibles : validation humaine recommandée avant automatisation complète.

## Limites et évolutions

- Pas d'authentification (démo) → ajouter `django.contrib.auth` + rôles (commercial/admin).
- Pas de DRF → ajouter pour l'offre C (API CRUD complète, permissions, pagination).
- Pas de RAG → le projet 1 n'en a pas besoin (qualification structurée). RAG réservé au projet 2/4.
- PostgreSQL + pgvector : prévus pour la production et les futurs projets IA.
