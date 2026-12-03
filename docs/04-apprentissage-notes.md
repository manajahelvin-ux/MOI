# 04 — Notes d'apprentissage (Ordre 3)

**Date :** 03/12/2026
**Objectif :** synthétiser les connaissances essentielles de chaque compétence, pour servir de référence quotidienne et de base à la skill.

> Ces notes sont une synthèse pédagogique à partir des documentations officielles collectées dans `02-documentation-officielle.md`. Elles ne remplacent pas la lecture des docs officielles.

## 1. Python — fondations

- **Types :** `int, float, str, bool, list, dict, tuple, set, None`
- **Structures :** `if/elif/else`, `for`, `while`, `try/except/finally`, `with` (fichiers)
- **Fonctions :** `def`, arguments, `*args/**kwargs`, `return`, docstrings
- **Classes :** `class`, `__init__`, méthodes, héritage, `@property`
- **Modules :** `import`, `pip install`, `venv` (environnements isolés)
- **Données :** `json`, `csv`, `requests` (API), `pathlib`, `datetime`
- **Bonnes pratiques :** PEP 8, type hints, logging (pas `print` en prod), gestion d'erreurs explicite

**Checklist intégration :** lire JSON → transformer → appeler API → gérer erreurs/retries → logger → tester.

## 2. Django — MVT

- **M**odèles : classes Python → tables SQL, `models.CharField`, `ForeignKey`, `Meta`, migrations (`makemigrations/migrate`)
- **V**ues : fonctions ou classes, `request` → `HttpResponse`, décorateurs `@login_required`
- **T**emplates : `{{ variable }}`, `{% for %}`, `{% if %}`, `{% csrf_token %}`, héritage `{% extends %}`
- **URLs :** `path()`, `include()`, paramètres `<int:id>`
- **Formulaires :** validation serveur, `ModelForm`, messages d'erreur
- **Auth :** `django.contrib.auth`, utilisateurs, groupes, permissions, sessions, hash mots de passe
- **Admin :** interface auto, `ModelAdmin`, `list_display`, `list_filter`
- **Tests :** `TestCase`, `Client`, couverture, `manage.py test`
- **Déploiement :** `check --deploy`, `DEBUG=False`, `SECRET_KEY` en env, fichiers statiques, WSGI/ASGI

**Règle :** jamais de SQL brut avec données utilisateur (injection). Toujours l'ORM.

## 3. DRF — API REST

- **Serializer :** convertit modèles ↔ JSON, validation, `ModelSerializer`
- **ViewSet :** `list, create, retrieve, update, partial_update, destroy`
- **Router :** génère les URLs automatiquement (`DefaultRouter`)
- **Permissions :** `IsAuthenticated`, `DjangoModelPermissions`, permissions par objet
- **Auth :** Session, Token, OAuth2 (via `django-oauth-toolkit`)
- **Throttling :** limiter le débit par utilisateur/IP
- **Pagination :** `PageNumberPagination`, `results/count/next/previous`
- **Tests :** `APIClient`, `assertEqual`, tests de permissions

**Exemple minimal :**
```python
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
```

## 4. n8n — automatisation

- **Workflow :** graphe de nœuds connectés, déclencheur (Trigger) → actions
- **Nœuds :** HTTP Request, Webhook, Gmail, Google Sheets, Code, IF, Switch, Merge, AI Agent
- **Expressions :** `{{ $json.champ }}`, `{{ $node["Nom"].json }}`, `{{ $now }}`
- **Credentials :** OAuth2, API Key, Basic Auth — stockés chiffrés, jamais en dur
- **Exécutions :** historique, logs, retry, erreurs (Error Workflow)
- **Code node :** JavaScript/Python pour logique custom, `return items`
- **JSON :** chaque item = objet JSON, arrays imbriqués, `JSON.stringify/parse`
- **Webhooks :** URL publique, POST JSON, signature, idempotence

**Pattern robuste :** Trigger → Valider → Transformer → Appeler API → Logger → Notifier. Toujours gérer les erreurs + retries + documentation.

## 5. PostgreSQL — données

- **SQL essentiel :** `CREATE TABLE, INSERT, SELECT, UPDATE, DELETE, JOIN, WHERE, GROUP BY, ORDER BY, LIMIT`
- **Types :** `INTEGER, BIGINT, TEXT, BOOLEAN, TIMESTAMP, NUMERIC, JSONB, UUID`
- **Contraintes :** `PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK`
- **Index :** accélère `WHERE/JOIN/ORDER BY`, à créer sur colonnes fréquentes
- **Transactions :** `BEGIN/COMMIT/ROLLBACK`, ACID
- **Sauvegardes :** `pg_dump`, PITR, réplication (WAL)
- **pgvector :** voir section 8

**Règle :** index + `EXPLAIN` pour vérifier les plans de requête avant mise en prod.

## 6. Docker — déploiement reproductible

- **Image :** paquet immuable (app + dépendances), construite depuis Dockerfile
- **Conteneur :** instance en cours d'exécution d'une image, jetable
- **Dockerfile :** `FROM, WORKDIR, COPY, RUN, EXPOSE, CMD/ENTRYPOINT`
- **Compose :** `services, volumes, networks, depends_on, env_file` — toute la stack en un fichier
- **Volumes :** données persistantes (DB, uploads), bind mounts (dev)
- **Réseaux :** communication inter-conteneurs par nom de service
- **Registre :** Docker Hub, `docker build/push/pull`, tags (`:latest`, `:1.0`)

**Exemple Compose (Django + Postgres) :**
```yaml
services:
  web:
    build: .
    ports: ["8000:8000"]
    depends_on: [db]
    environment: ["DATABASE_URL=postgres://app:secret@db:5432/app"]
  db:
    image: postgres:16
    volumes: [pgdata:/var/lib/postgresql/data]
volumes: { pgdata: {} }
```

## 7. LLM / OpenRouter — assistants IA

- **Tokens :** unités de texte (~0,75 mot/token en anglais), coût au million de tokens
- **Température :** 0 = déterministe, 1 = créatif ; pour métier : 0-0,3
- **Messages :** `system` (rôle/consignes), `user` (demande), `assistant` (réponse)
- **Streaming :** SSE (`stream: true`), tokens en temps réel
- **Structured Outputs :** `response_format: {type: "json_object"}` ou `json_schema` strict
- **Routing OpenRouter :** choisir modèle par prix/latence/contexte, fallback auto si erreur provider
- **Prompt engineering :** rôle clair, contexte, exemples (few-shot), format de sortie, contraintes, validation

**Prompt type assistant métier :**
```
Tu es un assistant commercial. Réponds uniquement à partir des documents fournis.
Si l'information n'est pas dans les documents, dis "Je ne sais pas".
Format : réponse courte + sources.
```

## 8. RAG + Embeddings + pgvector

- **Embeddings :** vecteurs représentant le sens, même modèle pour docs + requête
- **Chunking :** 500-1500 tokens, overlap 10-20 %, frontières sémantiques (paragraphes)
- **Recherche :** similarité cosinus (`<=>`), top-K (5-20), reranking, hybrid (vectoriel + BM25)
- **pgvector :** `vector(1536)`, index HNSW (`vector_cosine_ops`), `ORDER BY embedding <=> query LIMIT 5`
- **Évaluation :** précision des passages, fidélité (pas d'hallucination), citations sources, tests sur jeu de questions
- **Protection :** filtrer par `tenant_id`/permissions, ne jamais exposer documents non autorisés, validation humaine pour actions sensibles

**Pipeline complet :** Ingestion (PDF → chunks → embeddings → pgvector) → Requête (question → embedding → top-K → prompt augmenté → LLM → réponse + sources).

## 9. Tool Calling — agents qui agissent

- **Définition d'outil :** `name, description, parameters (JSON Schema), strict`
- **Flux 5 étapes :** requête+outils → tool call → exécution locale → résultat → réponse finale
- **Descriptions = prompts :** écrire pour le modèle (quand/quand pas appeler)
- **Sécurité :** valider arguments (injection), least privilege, erreurs retournées comme texte (pas d'exception), validation humaine pour actions sensibles
- **Limites :** < 20 outils par tour, descriptions concises (tokens), `parallel_tool_calls` pour appels indépendants

**Exemple d'outils métier :** `search_crm, get_order, create_task, send_email (avec validation), query_stock`.

## 10. API REST / Webhooks / OAuth2

- **REST :** stateless (chaque requête autonome), ressources via URLs, JSON, méthodes `GET/POST/PUT/PATCH/DELETE`
- **Codes HTTP :** 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 500 Server Error
- **Auth :** API Key (scripts simples), Bearer Token (OAuth2), Basic (déconseillé sauf legacy), mTLS (services internes)
- **OAuth2 flows :** Authorization Code + PKCE (apps utilisateur, défaut), Client Credentials (serveur→serveur), jamais Implicit ni Resource Owner Password
- **Scopes :** permissions minimales (`devices:read`, `devices:write`), tokens courts + refresh
- **Webhooks :** POST JSON à URL publique, signature HMAC (`X-Signature`), vérification côté récepteur, retries avec backoff, idempotence (clé unique)

**Règle :** HTTPS partout, secrets en variables d'env, jamais de token en log.

## 11. Git / GitHub — collaboration

- **Cycle :** `add → commit → push → PR → review → merge`
- **Branches :** `main` (stable), `feature/*`, `fix/*`, protection de `main`
- **Messages :** titre court (< 50 car.) + description détaillée
- **Conflits :** `merge/rebase`, résolution manuelle, tests après résolution
- **Undo :** `revert` (public), `reset` (local, jamais sur branche partagée)
- **Tags :** versions (`v1.0.0`), releases GitHub
- **Webhooks GitHub :** événements (push, PR, issue) → POST JSON signé

## 12. Web — HTML/CSS/JS/Bootstrap

- **HTML sémantique :** `header, nav, main, section, article, footer`, formulaires accessibles, `alt` images
- **CSS :** sélecteurs, spécificité, cascade, Flexbox (1D), Grid (2D), responsive (`@media`), variables
- **JavaScript :** variables, fonctions, DOM, événements, `fetch()` (API), `async/await`, JSON, erreurs
- **Bootstrap :** grille 12 colonnes, composants (navbar, cards, tables, forms, modals), utilitaires spacing
- **Accessibilité :** contraste, focus visible, labels, `aria-*` si nécessaire

**Pattern dashboard :** HTML sémantique + Bootstrap grid + fetch API → rendu JS → filtres + graphiques.

## 13. Sécurité / Tests — non-négociable

- **OWASP Top 10 :** A01 Broken Access Control (priorité 1), A02 Crypto Failures, A03 Injection, A04 Insecure Design, A05 Misconfiguration
- **Django natif :** ORM (anti-SQLi), échappement auto (anti-XSS), CSRF, `SecurityMiddleware`, `check --deploy`
- **Headers :** `Content-Security-Policy, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Strict-Transport-Security`
- **Secrets :** `SECRET_KEY` 50+ car. en env, rotation si exposée, jamais en Git
- **Tests :** unitaires, intégration, API, permissions, cas limites ; `pytest`, couverture, CI
- **Dépendances :** `pip audit`, mises à jour régulières, scan en CI
- **Logs :** erreurs, accès, auth — sans secrets, format structuré, alertes

**Checklist prod Django :**
- [ ] `DEBUG=False`, `ALLOWED_HOSTS` restrictif
- [ ] `SECURE_SSL_REDIRECT=True`, cookies Secure/HttpOnly
- [ ] CSRF activé, formulaires avec `{% csrf_token %}`
- [ ] Permissions vérifiées sur chaque vue/objet
- [ ] `check --deploy` sans warning critique
- [ ] Sauvegardes testées, restauration documentée
