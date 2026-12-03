# 03 — Formations officielles et parcours recommandés (Ordre 2)

**Date :** 03/12/2026
**Principe :** privilégier les formations **officielles, gratuites et maintenues** (éditeur / projet). Les formations payantes/certifiantes sont listées en complément.

## 1. Parcours officiel recommandé (gratuit, dans l'ordre)

### Étape 1 — Python (1-2 semaines)
- **Tutoriel officiel Python** : https://docs.python.org/3/tutorial/
- **Guide débutant** : https://wiki.python.org/moin/BeginnersGuide
- **Exercices :** variables, boucles, fonctions, classes, modules, gestion d'erreurs, `venv` + `pip`, lecture/écriture JSON/CSV.
- **Objectif de sortie :** écrire des scripts d'intégration (API, fichiers, base de données) sans erreur.

### Étape 2 — Django (3-4 semaines)
- **Tutoriel officiel en 8 parties** : https://docs.djangoproject.com/en/5.2/intro/tutorial01/
- **Topics :** modèles/migrations, vues/URLs, templates, formulaires, auth, admin, tests, déploiement.
- **Exercices :** app polls complète + app CRM simplifiée (utilisateurs, rôles, dashboard).
- **Objectif de sortie :** construire et déployer une application métier Django sécurisée.

### Étape 3 — DRF (1 semaine)
- **Tutoriel Quickstart DRF** : https://www.django-rest-framework.org/tutorial/quickstart/
- **Exercices :** API CRUD (serializers, ViewSets, routers), permissions, pagination, tests API.
- **Objectif de sortie :** exposer les données Django via une API REST documentée.

### Étape 4 — n8n (2 semaines) — PRIORITÉ COMMERCIALE
- **Académie officielle gratuite** : https://learn.n8n.io/
  - QS101 Quickstart (prise en main)
  - N8N101 Essentials (premiers workflows)
  - N8N102 APIs & Workflows connectés
  - N8N103 IA, Tests & Bonnes pratiques
- **Certificat par cours :** examen final ≥ 70 % → badge + certificat PDF (preuve de complétion, pas certification RNCP).
- **Exercices :** 3 workflows réels (formulaire → CRM → notification ; email → tri IA ; webhook → base de données).
- **Objectif de sortie :** vendre l'offre A (automatisation n8n 149 $).

### Étape 5 — PostgreSQL + SQL (1 semaine)
- **Documentation PostgreSQL** : https://www.postgresql.org/docs/
- **Exercices :** CREATE/SELECT/JOIN/WHERE/GROUP BY, index, transactions, sauvegardes.
- **Objectif de sortie :** modéliser et interroger une base métier sans faute.

### Étape 6 — Docker (1 semaine)
- **Get Started officiel (15 min)** : https://docs.docker.com/get-started/introduction/
- **Docker 101** : https://www.docker.com/101-tutorial/
- **Exercices :** Dockerfile Django, Compose (Django + PostgreSQL + n8n), volumes, push Docker Hub.
- **Objectif de sortie :** déployer n'importe quelle stack en une commande `docker compose up`.

### Étape 7 — IA / LLM / OpenRouter (2 semaines)
- **OpenRouter Docs** : https://openrouter.ai/docs/
- **Function Calling (OpenAI)** : https://developers.openai.com/api/docs/guides/function-calling
- **Exercices :** appel API, streaming, structured outputs (JSON), tool calling (météo, CRM, recherche).
- **Objectif de sortie :** construire un assistant IA avec outils autorisés.

### Étape 8 — RAG + pgvector (2 semaines)
- **Pinecone Learn RAG** : https://www.pinecone.io/learn/retrieval-augmented-generation/
- **Hugging Face RAG** : https://huggingface.co/docs/transformers/en/model_doc/rag
- **pgvector** : https://github.com/pgvector/pgvector
- **Exercices :** ingestion PDF → chunks → embeddings → pgvector → recherche → réponse sourcée.
- **Objectif de sortie :** vendre l'offre B (assistant documentaire 299 $).

### Étape 9 — Web (HTML/CSS/JS/Bootstrap) (1-2 semaines)
- **MDN Learn Web Development** : https://developer.mozilla.org/en-US/docs/MDN/Tutorials
- **Bootstrap Docs** : https://getbootstrap.com/docs/5.3/
- **Exercices :** page responsive, formulaire, fetch API, dashboard Bootstrap.
- **Objectif de sortie :** interfaces professionnelles pour CRM/dashboards.

### Étape 10 — Git/GitHub + Sécurité/Tests (en continu)
- **Pro Git (gratuit)** : https://git-scm.com/book/en/v2
- **OWASP Django Cheat Sheet** : https://cheatsheetseries.owasp.org/cheatsheets/Django_Security_Cheat_Sheet.html
- **Exercices :** workflow Git (branches, PR, review), `check --deploy`, tests automatisés, scan dépendances (`pip audit`).

**Durée totale indicative :** 12-16 semaines à 4-6 h/jour, en parallèle de la prospection (dès semaine 4 : projets 1-2).

## 2. Formations certifiantes / payantes (complément, optionnel)

| Organisme / Parcours | Type | Remarque |
|---|---|---|
| n8n Academy (officiel) | Gratuit, certificat de complétion | Preuve de formation, pas RNCP |
| Django Software Foundation | Communauté, pas de certification officielle | Tutoriel officiel = référence |
| Docker Certified Associate | Certification éditeur (payante) | Optionnel pour crédibilité |
| PostgreSQL / Oracle / AWS (bases) | Certifications éditeur | Optionnel, selon clients visés |
| Formations CPF (France) | RNCP / Répertoire spécifique | Finançables si certification enregistrée ; vérifier fiche Mon Compte Formation |
| OpenClassrooms / Coursera / edX | Parcours structurés | Complément, vérifier actualité (surtout n8n/IA qui évoluent vite) |

**Conseil :** ne pas attendre une certification pour prospecter. Le plan 2027 recommande de **vendre dès les projets 1-2** et d'apprendre en livrant.

## 3. Règle d'or pour les tutoriels tiers

n8n et les LLM évoluent vite (interfaces, noms de nœuds, modèles). Pour tout tutoriel non officiel :
1. Vérifier la **date** (moins de 6 mois de préférence).
2. Vérifier que les **noms de nœuds / endpoints** correspondent à la version actuelle.
3. Privilégier la **documentation officielle** en cas de doute.

## 4. Suivi de progression

Cocher au fur et à mesure dans `MEMORY.md` :
- [ ] Python — scripts d'intégration
- [ ] Django — app polls + CRM déployée
- [ ] DRF — API CRUD testée
- [ ] n8n — 3 workflows + certificat QS101/N8N101
- [ ] PostgreSQL — modélisation + requêtes
- [ ] Docker — Compose Django+Postgres+n8n
- [ ] OpenRouter — appel + tool calling
- [ ] RAG/pgvector — assistant documentaire
- [ ] Web — dashboard responsive
- [ ] Git/Sécurité — PR + checklist prod
