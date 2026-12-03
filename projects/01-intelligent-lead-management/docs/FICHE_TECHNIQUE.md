# Fiche technique — Intelligent Lead Management

## Stack

| Couche | Technologie | Version / Note |
|---|---|---|
| Langage | Python | 3.11+ (testé 3.11, Docker 3.12) |
| Framework web | Django | 5.2 LTS |
| Base démo | SQLite | Aucune install requise |
| Base production | PostgreSQL 16 | + `psycopg[binary]`, voir § Production |
| Automation | n8n | Workflow JSON importable |
| IA | OpenRouter (optionnel) | Modèle par défaut `openai/gpt-4o-mini`, température 0,2 |
| Frontend | HTML5 + Bootstrap 5 (CDN) | Interface FR responsive |
| Déploiement démo | Docker Compose | Django + n8n |

**Dépendances Python :** `Django` uniquement (le reste = stdlib : `urllib`, `json`, `logging`).

## Endpoints

| Méthode | URL | Usage |
|---|---|---|
| GET | `/` | Accueil + formulaire étape 1 |
| GET/POST | `/qualification/` | Wizard 2 étapes (étape 2 via `?etape=2`) |
| GET | `/merci/<id>/` | Confirmation + récapitulatif |
| GET | `/crm/` | Dashboard (filtres `?statut=&priorite=`) |
| GET/POST | `/prospects/<id>/` | Fiche prospect (statut + relance) |
| GET | `/relances/` | Relances en attente |
| GET | `/relances/<id>/faite/` | Marquer une relance comme faite |
| POST | `/webhook/prospect/` | **n8n → Django** : crée + qualifie (JSON, voir ci-dessous) |
| GET | `/admin/` | Administration Django |

### Webhook n8n → Django

```
POST /webhook/prospect/
Content-Type: application/json
{
  "nom": "Sarah Rakoto",
  "email": "sarah@agence-plus.mg",
  "telephone": "+261 34 12 345 67",
  "entreprise": "Agence Plus",
  "secteur": "Agence marketing",
  "besoin": "Automatiser la qualification des prospects...",
  "budget": "1500_5000",
  "delai": "1_mois",
  "taille": "11_50"
}
→ 201 { "id": 1, "score": 82, "priorite": "chaud", "mode": "regles", "url_crm": "/prospects/1/" }
→ 400 { "erreur": "Champs requis : nom, email, besoin" }
```

Valeurs acceptées : `budget` ∈ {inconnu, moins_500, 500_1500, 1500_5000, plus_5000} · `delai` ∈ {inconnu, urgent, 1_mois, 3_mois, flexible} · `taille` ∈ {inconnu, 1_10, 11_50, 51_200, plus_200}.

## Variables d'environnement

| Variable | Défaut | Description |
|---|---|---|
| `SECRET_KEY` | dev-only | Clé secrète Django (50+ car. en production) |
| `DEBUG` | `True` | `False` en production |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Hôtes autorisés (séparés par virgules) |
| `COMMERCIAL_EMAIL` | `commercial@entreprise-exemple.com` | Destinataire des alertes prospects |
| `COMMERCIAL_NOM` | `Commercial` | Nom du commercial assigné par défaut |
| `OPENROUTER_API_KEY` | *(vide)* | Clé API OpenRouter (vide = mode règles) |
| `OPENROUTER_MODEL` | `openai/gpt-4o-mini` | Modèle LLM à utiliser |
| `N8N_WEBHOOK_URL` | *(vide)* | URL webhook n8n (Django → n8n, optionnel) |

## Commandes

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo        # données démo
python manage.py runserver        # http://127.0.0.1:8000/
python manage.py test             # tests automatisés
python manage.py check --deploy   # checklist sécurité (production)
python manage.py createsuperuser  # accès /admin/
```

## Mise en production (checklist)

- [ ] `DEBUG=False`, `SECRET_KEY` fort en variable d'env, `ALLOWED_HOSTS` restrictif
- [ ] PostgreSQL : installer `psycopg[binary]`, configurer `DATABASES` (ENGINE `postgresql`), tester sauvegardes
- [ ] HTTPS (reverse proxy Nginx/Traefik) + `SECURE_SSL_REDIRECT=True` (déjà activé si `DEBUG=False`)
- [ ] SMTP réel : remplacer `EMAIL_BACKEND` console par SMTP + `DEFAULT_FROM_EMAIL` valide
- [ ] Protéger `/webhook/prospect/` : token partagé `X-Webhook-Token` + HTTPS + rate limiting
- [ ] Authentification : activer `django.contrib.auth`, rôles commercial/admin, permissions sur le CRM
- [ ] `python manage.py check --deploy` sans warning critique
- [ ] `pip audit` sur les dépendances, mises à jour régulières
- [ ] Validation humaine des envois sensibles avant automatisation complète
- [ ] Docker : `docker compose up --build` (web + n8n), volumes persistants, `.env` non commité

## Coûts indicatifs (démo)

- Django + SQLite + n8n self-hosted : **0 $** (serveur/VPS à prévoir en production : ~5-20 $/mois).
- OpenRouter : uniquement si clé configurée (quelques centimes par prospect qualifié selon modèle).
- n8n Cloud (optionnel) : essai 14 jours gratuit, puis dès ~20 $/mois.
