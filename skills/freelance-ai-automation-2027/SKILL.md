---
name: freelance-ai-automation-2027
description: Skill dédiée au plan freelance 2027 — AI Automation & Business Software Developer. À utiliser pour tout projet d'automatisation n8n, d'assistant IA/RAG, de CRM/app Django, de portfolio, d'offre commerciale ou de prospection (France/Belgique/Madagascar). Vendre le résultat client, pas la technologie.
---

# Skill — Freelance AI Automation 2027

## Quand utiliser cette skill

Utiliser cette skill dès qu'une tâche concerne :
- Automatisation n8n / API / Webhooks / intégrations
- Assistant IA, RAG, embeddings, pgvector, OpenRouter/LLM, tool calling
- Application Django / DRF / CRM / Stock+Caisse / dashboard
- Projet portfolio (les 5 projets du plan), offre commerciale, prospection, pricing
- Documentation officielle, formation, ou checklist de mise en production

**Lire d'abord :** `MEMORY.md` (mémoire persistante) puis les docs concernées dans `docs/`.

## Principes non-négociables

1. **Résultat avant techno.** Chaque livrable et chaque message client doit formuler le bénéfice : temps gagné, erreurs réduites, suivi amélioré, information accessible.
2. **Automatisation d'abord (45 %).** Proposer le workflow n8n le plus simple qui résout le problème avant une app custom.
3. **Validation humaine** pour toute action sensible : envoi, paiement, suppression, accès à des données, modification de production.
4. **Sécurité :** HTTPS, secrets en variables d'environnement (jamais en Git ni en log), permissions vérifiées sur chaque endpoint/objet, `DEBUG=False` en prod, checklist OWASP/Django (`docs/04-apprentissage-notes.md` §13).
5. **Documentation officielle uniquement.** Ne jamais inventer un endpoint, un paramètre ou un comportement. Vérifier dans `docs/02-documentation-officielle.md` (Python, Django, DRF, n8n, PostgreSQL/pgvector, Docker, OpenRouter, RAG, REST/OAuth2, Git, MDN, OWASP).
6. **Prudence financière.** Objectifs 2027 = hypothèses à tester, jamais des garanties. Ne pas promettre un revenu.
7. **Traçabilité.** Tout livrable inclut : code, README, démo (vidéo 2-3 min ou lien), schéma d'architecture, fiche technique. Mettre à jour `MEMORY.md` après chaque jalon.

## Workflow standard

### A. Cadrage (avant de coder)
- Identifier le **problème commercial** (tâches répétitives ? leads perdus ? saisie manuelle ? suivi absent ?).
- Définir le **résultat vendu** en une phrase mesurable.
- Choisir la **spécialisation** : automatisation (défaut) / agent IA / backend Django.
- Lister les **intégrations** (API, webhooks, OAuth2), les **données** (PostgreSQL), les **permissions** et les **actions sensibles** (validation humaine).
- Vérifier les **docs officielles** concernées avant d'écrire du code.

### B. Construction
- **n8n :** Trigger → Valider → Transformer → Appeler API → Logger → Notifier. Expressions `{{ $json }}`, credentials sécurisés, Error Workflow + retries, documentation du workflow.
- **Django/DRF :** modèles → migrations → vues/ViewSets → serializers → routers → permissions → templates Bootstrap → tests. ORM uniquement (jamais de SQL brut avec données utilisateur).
- **IA/RAG :** ingestion (chunks 500-1500 tokens, overlap 10-20 %) → embeddings (même modèle docs+requête) → pgvector (HNSW, `<=>` cosinus) → top-K → prompt augmenté → LLM (température 0-0,3) → réponse + sources. Évaluer fidélité et précision.
- **Tool Calling :** définir outils (name/description/JSON Schema strict), flux 5 étapes, valider arguments, least privilege, erreurs retournées comme texte.
- **Docker :** Dockerfile + Compose (web + db + n8n), volumes persistants, `docker compose up` reproductible.

### C. Qualité / Mise en production
- Tests automatisés (Django TestCase, APIClient, cas limites, permissions).
- Checklist sécurité : `DEBUG=False`, `SECRET_KEY` en env, `ALLOWED_HOSTS`, `SECURE_SSL_REDIRECT`, cookies Secure, CSRF, `check --deploy`, headers, `pip audit`, sauvegardes testées.
- Logs sans secrets, erreurs gérées, retries documentés.
- Démo : vidéo 2-3 min, captures, schéma, fiche technique, lien en ligne si possible.

### D. Commercialisation
- Publier les 3 offres prioritaires : **A n8n (149 $)**, **B assistant documentaire (299 $)**, **C CRM Django (499 $)** — voir `MEMORY.md` §7 pour livrables exacts.
- Conditions : livrables/limites/critères d'acceptation, acompte + jalons, frais tiers exclus, maintenance séparée, transfert de propriété.
- Prospection : LinkedIn (priorité 1), Upwork, ComeUp, direct MG. Routine 4-6 h/jour (voir `MEMORY.md` §8). Mesurer réponses → RDV → propositions → contrats.

## Références rapides

| Besoin | Fichier |
|---|---|
| Objectif, positionnement, priorités, offres, clients | `MEMORY.md` |
| Synthèse recherche | `docs/01-recherche-synthese.md` |
| Docs officielles + URLs | `docs/02-documentation-officielle.md` |
| Parcours formation (12-16 sem.) | `docs/03-formations.md` |
| Notes d'apprentissage par compétence | `docs/04-apprentissage-notes.md` |
| Plan source (9 pages) | `Plan_professionnel_freelance_2027_sections_1_a_8.docx` |
| Infographie | `docs/assets/infographie_plan_2027.png` |

## Garde-fous

- Ne pas proposer React/Kubernetes/ML avancé sauf exigence client explicite.
- Ne pas automatiser une action sensible sans validation humaine.
- Ne pas exposer de secret, token ou donnée client dans le code, les logs ou les commits.
- Ne pas garantir un revenu ou un délai irréaliste. Présenter les tarifs comme fourchettes de lancement à tester.
- En cas de doute sur une API ou un comportement, **consulter la documentation officielle** listée ci-dessus avant de continuer.
