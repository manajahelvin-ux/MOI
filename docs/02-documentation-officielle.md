# 02 — Collecte des documentations officielles (Ordre 2)

**Date :** 03/12/2026
**Principe :** uniquement des sources officielles (éditeur / projet open-source). Les liens sont vérifiés au 03/12/2026.

## 1. Python

| Ressource | URL | Usage |
|---|---|---|
| Documentation officielle Python 3 | https://docs.python.org/3/ | Référence langage + bibliothèque standard |
| Portail documentation | https://www.python.org/doc/ | Versions, tutoriel, HOWTOs, FAQ |
| Tutoriel Python | https://docs.python.org/3/tutorial/ | Parcours débutant officiel |
| Guide débutant | https://wiki.python.org/moin/BeginnersGuide | Entrée pour débutants |
| Packaging User Guide | https://packaging.python.org/ | pip, venv, paquets |

**À retenir :** Python 3.15.x est la version documentée (oct. 2026). Travailler en Python 3.12+ stable pour les projets clients.

## 2. Django

| Ressource | URL | Usage |
|---|---|---|
| Documentation Django 5.2 (stable) | https://docs.djangoproject.com/en/5.2/ | Référence complète |
| Démarrage Django | https://www.djangoproject.com/start/ | Installation + tutoriel polls |
| Tutoriel officiel (8 parties) | https://docs.djangoproject.com/en/5.2/intro/tutorial01/ | Construire une app polls de bout en bout |
| Topics : modèles, vues, templates, formulaires, auth, admin, tests, déploiement | https://docs.djangoproject.com/en/5.2/topics/ | Guides thématiques |
| Référence API | https://docs.djangoproject.com/en/5.2/ref/ | Détail classes/fonctions |

**Parcours conseillé :** Installation → Tutoriel parties 1-8 → Topics modèles/vues/templates → Auth + Admin → Tests → Déploiement (checklist).

## 3. Django REST Framework (DRF)

| Ressource | URL | Usage |
|---|---|---|
| Site officiel DRF | https://www.django-rest-framework.org/ | Documentation + tutoriel |
| Tutoriel Quickstart | https://www.django-rest-framework.org/tutorial/quickstart/ | Première API en 10 min |
| Guide API (serializers, vues, routers, permissions) | https://www.django-rest-framework.org/api-guide/ | Référence |
| Code source | https://github.com/encode/django-rest-framework | Exemples, issues |

**Concepts clés :** Serializer (JSON ↔ objets), ViewSet (list/create/retrieve/update/destroy), Router (URLs auto), Permissions/Throttling, Pagination.

## 4. n8n

| Ressource | URL | Usage |
|---|---|---|
| Documentation officielle | https://docs.n8n.io/ | Référence complète |
| Workflows | https://docs.n8n.io/workflows/ | Créer, exécuter, déboguer |
| Comprendre les workflows | https://docs.n8n.io/build/understand-workflows | Composants, exécutions |
| Code source | https://github.com/n8n-io/n8n | 400+ intégrations, templates |
| Docs source (GitHub) | https://github.com/n8n-io/n8n-docs | Contenu docs en Markdown |
| Académie officielle | https://learn.n8n.io/ | Cours gratuits QS101/N8N101/N8N102/N8N103 |
| Éducation / certification | https://n8n.io/education | Infos certification |

**Installation locale (test) :**
```bash
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
# Ouvrir http://localhost:5678
```

**Concepts clés :** Workflow = nœuds connectés, Expressions `{{ $json }}`, Credentials sécurisés, Executions (logs), Code node JS/Python, JSON entre nœuds.

## 5. PostgreSQL + pgvector

| Ressource | URL | Usage |
|---|---|---|
| Documentation PostgreSQL | https://www.postgresql.org/docs/ | SQL, administration |
| pgvector (GitHub officiel) | https://github.com/pgvector/pgvector | Extension vectorielle |
| Référence pgvector | https://pgvector.app/docs/ | Types, opérateurs, index, réglages |

**Concepts clés :**
```sql
CREATE EXTENSION vector;
CREATE TABLE items (id bigserial PRIMARY KEY, embedding vector(1536));
SELECT * FROM items ORDER BY embedding <=> '[...]' LIMIT 5; -- cosinus
CREATE INDEX ON items USING hnsw (embedding vector_cosine_ops);
```
Opérateurs : `<->` L2, `<=>` cosinus, `<#>` produit scalaire négatif, `<+>` L1. Index : HNSW (recommandé, données changeantes) vs IVFFlat (gros volumes statiques).

## 6. Docker

| Ressource | URL | Usage |
|---|---|---|
| Documentation officielle | https://docs.docker.com/ | Référence complète |
| Get Started | https://docs.docker.com/get-started/introduction/ | Tutoriel 15 min : pull/run/build/push |
| Docker 101 | https://www.docker.com/101-tutorial/ | Tutoriel auto-guidé |
| Docker Learn | https://docs.docker.com/get-started/tutorials/run-an-app/ | Parcours conteneurs + Compose |
| Docs source | https://github.com/docker/docs | Contenu en Markdown |

**Concepts clés :** Image (paquet) vs Conteneur (instance), Dockerfile, Compose (multi-services), Volumes (données persistantes), Réseaux, Docker Hub (registre).

## 7. IA / LLM / OpenRouter

| Ressource | URL | Usage |
|---|---|---|
| OpenRouter Docs | https://openrouter.ai/docs/ | API unifiée 400+ modèles |
| API Reference Overview | https://openrouter.ai/docs/api_reference/overview | Chat Completions, Responses API, streaming |
| Models API | https://openrouter.ai/docs/api_reference/models | Lister/filtrer modèles, prix, contexte |
| Models Overview | https://openrouter.ai/docs/guides/overview/models | Choisir un modèle |
| FAQ | https://openrouter.ai/docs/faq | Crédits, rate limits, SDK |
| OpenAPI spec | https://openrouter.ai/openapi.yaml | Schéma complet |

**Exemple d'appel :**
```bash
curl https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"openai/gpt-4o-mini","messages":[{"role":"user","content":"Bonjour"}]}'
```

## 8. RAG / Embeddings / Tool Calling

| Ressource | URL | Usage |
|---|---|---|
| Hugging Face — RAG | https://huggingface.co/docs/transformers/en/model_doc/rag | Retriever + Generator |
| Pinecone Learn — RAG | https://www.pinecone.io/learn/retrieval-augmented-generation/ | Ingestion → Retrieval → Augmentation → Génération |
| IBM watsonx — Embeddings + RAG | https://dataplatform.cloud.ibm.com/docs/content/wsj/analyze-data/fm-embedding-rag.html | Pipeline embeddings |
| OpenAI — Function Calling | https://developers.openai.com/api/docs/guides/function-calling | Tool Calling en 5 étapes |

**Pipeline RAG (4 étapes) :**
1. **Chunk** : découper documents (500-1500 tokens, overlap 10-20 %)
2. **Embed** : vectoriser chaque chunk (même modèle pour docs + requête)
3. **Index** : stocker vecteurs (pgvector, Pinecone, Qdrant...)
4. **Retrieve** : chercher top-K similaires → injecter dans prompt → générer

**Tool Calling (5 étapes) :** 1) Envoyer requête + outils, 2) Recevoir tool call, 3) Exécuter en local, 4) Renvoyer résultat, 5) Réponse finale.

## 9. API REST / Webhooks / OAuth2

| Ressource | URL | Usage |
|---|---|---|
| MDN — Web Docs (HTTP, APIs) | https://developer.mozilla.org/en-US/docs/Web | Référence HTTP/REST |
| REST API Authentication | https://restfulapi.net/rest-api-authentication/ | API keys, OAuth 2.0, Bearer |
| RFC 6749 (OAuth 2.0) | https://www.rfc-editor.org/rfc/rfc6749 | Framework OAuth |
| RFC 7636 (PKCE) | https://www.rfc-editor.org/rfc/rfc7636 | Sécurité apps publiques |
| RFC 9700 (Best Practice) | https://www.rfc-editor.org/rfc/rfc9700 | Recommandations 2025 |
| GitHub — Webhooks REST | https://docs.github.com/en/rest/apps/webhooks | Exemple webhooks + signature |

**Règles :** HTTPS obligatoire, token en header `Authorization: Bearer`, 401 si credential invalide, 403 si permission manquante, signature HMAC pour webhooks, scopes minimaux.

## 10. Git / GitHub

| Ressource | URL | Usage |
|---|---|---|
| Documentation Git | https://git-scm.com/docs | Référence complète |
| Tutoriel Git | https://git-scm.com/docs/gittutorial | Import, commit, partage |
| Apprendre Git | https://git-scm.com/learn | Pro Git (livre gratuit), vidéos |
| GitHub Docs | https://docs.github.com/ | API, webhooks, Actions |

**Commandes essentielles :** `init, add, commit, status, log, branch, checkout/switch, merge, push, pull, fetch, stash, tag, diff, revert, rebase`.

## 11. Web : HTML / CSS / JavaScript / Bootstrap

| Ressource | URL | Usage |
|---|---|---|
| MDN — Tutoriels Web | https://developer.mozilla.org/en-US/docs/MDN/Tutorials | Parcours HTML/CSS/JS |
| MDN — Web Technology | https://developer.mozilla.org/en-US/docs/Web | Référence HTML/CSS/JS/HTTP |
| MDN — Guides développeurs | https://developer.mozilla.org/en-US/docs/MDN/Guides | Guides orientés objectifs |
| Bootstrap Docs | https://getbootstrap.com/docs/5.3/ | Grille, composants, utilitaires |

## 12. Sécurité web / Tests

| Ressource | URL | Usage |
|---|---|---|
| OWASP — Django Security Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Django_Security_Cheat_Sheet.html | Checklist sécurité Django |
| OWASP — Web Security Testing Guide | https://wstg.owasp.org/ | Tests de sécurité |
| OWASP — Cheat Sheet Series | https://cheatsheetseries.owasp.org/ | Guides par technologie |
| Django — Testing | https://docs.djangoproject.com/en/5.2/topics/testing/ | Tests unitaires/intégration |
| Django — Deployment Checklist | https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/ | Mise en production sécurisée |

**Checklist Django prod :** `DEBUG=False`, `SECRET_KEY` en variable d'env (50+ car.), `ALLOWED_HOSTS` restrictif, `SECURE_SSL_REDIRECT=True`, cookies Secure, CSRF activé, `check --deploy` OK.
