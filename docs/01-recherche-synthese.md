# 01 — Synthèse de recherche (Ordre 1)

**Date :** 03/12/2026
**Source principale :** `Plan_professionnel_freelance_2027_sections_1_a_8.docx` (9 pages, 8 sections)
**Objectif :** identifier les compétences nécessaires, puis collecter les documentations officielles et formations dédiées.

## 1. Périmètre de la recherche

Les compétences à couvrir viennent directement du plan 2027 :

| Axe | Compétences |
|---|---|
| **Automatisation & intégration (45 %)** | n8n, API REST/JSON, Webhooks, Python, OAuth2, PostgreSQL, Make/Zapier (connaissance), Docker, Logs/erreurs |
| **Agents IA (30 %)** | Python, API LLM/OpenRouter, Prompt engineering, Function/Tool Calling, RAG, Embeddings/recherche vectorielle, PostgreSQL/pgvector, Évaluation, Protection des données |
| **Backend & SaaS (25 %)** | Django, Django REST Framework, PostgreSQL, HTML/CSS/Bootstrap, JavaScript, Auth/permissions, Tests, Git/GitHub, Docker/déploiement, Sécurité web |

Technologies transversales : Python, JavaScript, Django, HTML5, CSS, Bootstrap, n8n, API REST, Webhooks, PostgreSQL, SQL, LLM, OpenRouter, RAG, Git, Docker.

## 2. Méthode

- Recherche web ciblée sur les **sites officiels** (python.org, docs.djangoproject.com, docs.n8n.io, postgresql.org, docs.docker.com, openrouter.ai, git-scm.com, developer.mozilla.org, owasp.org).
- Vérification des URLs officielles et des parcours d'apprentissage (tutoriels officiels, académies éditeur).
- Priorité donnée aux sources **officielles et maintenues** plutôt qu'aux blogs non officiels.

## 3. Résultats par compétence

### Python
Documentation officielle Python 3 (docs.python.org) avec tutoriel, référence bibliothèque et langage. Version documentée : Python 3.15.x (octobre 2026). Point d'entrée : Tutoriel + Guide débutant sur python.org/doc.

### Django + DRF
Documentation officielle Django (docs.djangoproject.com) : tutoriel en 8 parties (polls), guides thématiques (modèles, vues, templates, formulaires, auth, admin, tests, déploiement). DRF (django-rest-framework.org) : tutoriel quickstart + guide API (serializers, vues/ViewSets, routers, permissions, throttling, pagination).

### n8n
Documentation officielle (docs.n8n.io) : workflows, nœuds, expressions, credentials, exécutions, Code node (JS/Python), intégration IA. Académie officielle gratuite (learn.n8n.io) : QS101 Quickstart, N8N101 Essentials, N8N102 APIs & Workflows connectés, N8N103 IA/Tests/Bonnes pratiques. Certificat par cours à 70 % (badge Accredible, pas une certification formelle RNCP).

### PostgreSQL + pgvector
PostgreSQL : documentation officielle (postgresql.org/docs). pgvector (github.com/pgvector/pgvector) : extension de recherche vectorielle pour Postgres (13+), types vector/halfvec/bit/sparsevec, opérateurs de distance, index HNSW/IVFFlat. Référence : pgvector.app/docs.

### Docker
Documentation officielle (docs.docker.com) : Get Started, concepts image/conteneur, Dockerfile, Compose, volumes, réseaux. Tutoriel Docker 101 (docker.com/101-tutorial) et parcours Docker Learn.

### IA / LLM / OpenRouter / RAG
OpenRouter (openrouter.ai/docs) : API unifiée 400+ modèles, Chat Completions + Responses API, streaming SSE, structured outputs, plugins, routing. RAG : pipeline en 4 étapes (chunk → embed → index → retrieve), embeddings, recherche vectorielle, reranking, hybrid search. Références : Hugging Face Transformers (RAG), Pinecone Learn (RAG), IBM watsonx (embeddings + RAG).

### API REST / Webhooks / OAuth2
Concepts : REST stateless, JSON, méthodes HTTP, codes de statut, authentification (API key, Bearer, OAuth 2.0). OAuth 2.0 : Authorization Code + PKCE (apps avec utilisateur), Client Credentials (serveur à serveur), RFC 6749/6750/7636/9700. Webhooks : POST JSON, signature HMAC, vérification, retries.

### Git / GitHub
Documentation officielle (git-scm.com/docs) : gittutorial, référence complète, Pro Git (livre gratuit). GitHub Docs (docs.github.com) : webhooks, API REST.

### Web : HTML/CSS/JS/Bootstrap
MDN Web Docs (developer.mozilla.org) : plus de 14 000 pages, parcours Learn Web Development (HTML, CSS, JavaScript, Web APIs), guides développeurs. Bootstrap : documentation officielle (getbootstrap.com) pour composants et grille.

### Sécurité web / Tests
OWASP : Cheat Sheet Series (Django Security), Web Security Testing Guide (WSTG), Top 10. Django : protections intégrées (ORM anti-injection SQL, échappement auto anti-XSS, CSRF, SecurityMiddleware, check --deploy). Tests : documentation Django Testing + pytest.

## 4. Conclusion de la recherche

Toutes les compétences du plan 2027 disposent d'une **documentation officielle gratuite et maintenue** + au moins un **tutoriel officiel pas-à-pas**. La stratégie d'apprentissage retenue :

1. Suivre les tutoriels officiels dans l'ordre (Python → Django → n8n → Docker → PostgreSQL → IA/RAG).
2. Construire les 5 projets portfolio en appliquant chaque compétence.
3. Utiliser la documentation officielle comme référence quotidienne (pas de tutoriels tiers obsolètes, surtout pour n8n qui évolue vite).

Voir :
- `02-documentation-officielle.md` pour la collecte complète avec liens.
- `03-formations.md` pour les parcours de formation.
- `04-apprentissage-notes.md` pour les notes d'apprentissage synthétisées.
