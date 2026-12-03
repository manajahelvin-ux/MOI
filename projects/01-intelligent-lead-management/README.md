# Projet 1 — Intelligent Lead Management

**Projet portfolio prioritaire** (plan freelance 2027, section 4).

> **Démonstration commerciale :** démontrer comment une entreprise peut mieux traiter ses prospects — aucun lead perdu, qualification en 2 minutes, commercial notifié, relances suivies.

## Le problème résolu

Les PME, agences marketing, e-commerce et commerces reçoivent des prospects par formulaire, WhatsApp ou email, puis les traitent à la main : retards, oublis, relances perdues, pas de priorisation. Résultat : des prospects chauds refroidissent avant d'être recontactés.

## La solution

1. **Contact** — le prospect remplit un formulaire (ou une page conversationnelle).
2. **Qualification IA** — l'agent identifie le besoin et pose 3 questions (budget, délai, taille), puis calcule un **score 0-100** et une **priorité** 🔥 Chaud / 🟡 Tiède / 🔵 Froid, avec résumé et prochaine action recommandée.
3. **CRM Django** — les données validées sont enregistrées dans un CRM (fiche complète, statuts, dashboard).
4. **Notification + relances** — le commercial est notifié (email + webhook n8n → Slack/Sheets), les relances sont planifiées, suivies et signalées si en retard.

**Technologies :** Django, n8n, Python, API LLM (OpenRouter, optionnel), PostgreSQL (production) / SQLite (démo).

## Démarrage rapide (démo locale)

```bash
cd projects/01-intelligent-lead-management
python3 -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo        # 6 prospects démo + relances
python manage.py runserver
```

Ouvrir :
- **Accueil + formulaire :** http://127.0.0.1:8000/
- **Qualification IA (wizard 2 étapes) :** http://127.0.0.1:8000/qualification/
- **CRM (dashboard) :** http://127.0.0.1:8000/crm/
- **Relances :** http://127.0.0.1:8000/relances/
- **Admin Django :** http://127.0.0.1:8000/admin/ (créer un superuser : `python manage.py createsuperuser`)

Les emails de notification s'affichent **dans le terminal** (backend console). Sans clé OpenRouter, l'agent fonctionne en **mode règles** (score transparent, aucun coût).

## Tests

```bash
python manage.py test
```

Couverture : score/priorité, parcours qualification complet, webhook n8n, relances en retard.

## Agent IA : 2 modes

| Mode | Condition | Comportement |
|---|---|---|
| **Règles** (défaut) | Pas de clé API | Score déterministe + résumé par gabarits. Testable, reproductible. |
| **LLM** | `OPENROUTER_API_KEY` définie | Résumé + prochaine action générés par le modèle (température 0,2), repli auto sur les règles si erreur. Le score reste calculé par les règles (transparence). |

Configuration : copier `.env.example` en `.env` (ou exporter les variables). Voir `docs/FICHE_TECHNIQUE.md`.

## n8n

Workflow importable : [`n8n/workflow-lead-management.json`](n8n/workflow-lead-management.json) + guide [`n8n/README.md`](n8n/README.md).
Flux : Webhook → Django (crée + qualifie) → IF chaud ? → Slack alerte/info → Google Sheets (journal).

## Documentation du projet

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — schéma, flux, sécurité, limites
- [`docs/FICHE_TECHNIQUE.md`](docs/FICHE_TECHNIQUE.md) — stack, modèles, endpoints, variables, mise en production (PostgreSQL, HTTPS, SMTP)
- [`docs/SCRIPT_DEMO.md`](docs/SCRIPT_DEMO.md) — script de démonstration vidéo 2-3 minutes

## Structure

```
01-intelligent-lead-management/
├── manage.py, requirements.txt, Dockerfile, docker-compose.yml
├── lead_management/          # Configuration Django (settings, urls)
├── leads/                    # Application CRM
│   ├── models.py             # Prospect, Relance, NotificationLog
│   ├── agent.py              # Agent IA (règles + LLM OpenRouter)
│   ├── notifications.py      # Email commercial + webhook n8n
│   ├── views.py, forms.py, urls.py, admin.py, tests.py
│   ├── templates/leads/      # Interface Bootstrap (FR)
│   └── management/commands/seed_demo.py
├── n8n/                      # Workflow n8n importable
└── docs/                     # Architecture, fiche technique, script démo
```

## Limites assumées (démo MVP)

- Authentification : pas de comptes utilisateurs (démo). En production : `django.contrib.auth` + permissions par rôle.
- Email : backend console. En production : SMTP réel + validation humaine des envois sensibles.
- Base : SQLite. En production : PostgreSQL (+ pgvector si RAG ajouté plus tard).
- Webhook n8n : sans token en démo. En production : token partagé + HTTPS.
- Pas de DRF : l'API se limite au webhook JSON. DRF pourra être ajouté pour l'offre C (CRM complet).
