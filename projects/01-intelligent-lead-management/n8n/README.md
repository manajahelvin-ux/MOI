# Workflow n8n — Intelligent Lead Management

**Fichier :** `workflow-lead-management.json` (importable tel quel dans n8n)

## Flux

```
Formulaire / Page conversationnelle / Autre source
        │  POST JSON {nom, email, besoin, ...}
        ▼
[Webhook n8n]  POST /webhook/lead-qualification
        │
        ▼
[Django POST /webhook/prospect/]  → crée le Prospect, analyse IA (score/priorité/résumé), notifie
        │  {id, score, priorite, url_crm}
        ▼
[IF priorite == "chaud" ?]
   ├─ OUI → [Slack alerte 🔥] ─┐
   └─ NON → [Slack info] ─────┤
                              ▼
                    [Google Sheets — journal]
```

## Import dans n8n

1. Ouvrir n8n (Cloud ou self-hosted Docker : `docker run -p 5678:5678 n8nio/n8n`).
2. **Workflows → Import from File** → sélectionner `workflow-lead-management.json`.
3. Configurer les credentials : **Slack** (canal commercial) et **Google Sheets** (feuille `Prospects` avec en-têtes : Date, Nom, Email, Entreprise, Score, Priorité, URL CRM).
4. Définir les variables d'environnement n8n :
   - `DJANGO_WEBHOOK_URL` : URL publique de Django (ex. `https://crm.votredomaine.com/webhook/prospect/`)
   - `GOOGLE_SHEET_ID` : ID de la feuille de journal
5. **Activer** le workflow et copier l'URL du webhook (`.../webhook/lead-qualification`).
6. Tester avec :
```bash
curl -X POST https://VOTRE-N8N/webhook/lead-qualification \
  -H "Content-Type: application/json" \
  -d '{"nom":"Test n8n","email":"test@exemple.com","besoin":"Automatiser la qualification de nos prospects pour notre agence.","budget":"1500_5000","delai":"1_mois","taille":"11_50"}'
```
7. Vérifier : prospect créé dans `/crm/`, alerte Slack reçue, ligne ajoutée dans Google Sheets.

## Sens inverse (Django → n8n)

Django peut aussi **pousser** chaque prospect qualifié vers n8n via `N8N_WEBHOOK_URL` (voir `leads/notifications.py`). Dans ce cas, le nœud Webhook n8n reçoit directement le payload Django (même format + `score`, `priorite`, `resume_ia`, `url_crm`) et peut brancher Gmail/Slack/Sheets en aval sans passer par le nœud HTTP Django.

## Sécurité (production)

- Protéger `/webhook/prospect/` par un token partagé (header `X-Webhook-Token`) + HTTPS.
- Ne jamais exposer les credentials n8n dans le JSON (ils restent dans n8n).
- Tester les retries et le Error Workflow avant mise en production.
