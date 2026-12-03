# Script de démonstration vidéo (2-3 minutes)

**Objectif commercial :** démontrer comment une entreprise peut mieux traiter ses prospects.
**Matériel :** navigateur plein écran, terminal visible (pour les emails console), données démo chargées (`python manage.py seed_demo`).

## Avant de filmer (30 s de préparation)

1. Lancer le serveur : `python manage.py runserver`
2. Charger les données démo : `python manage.py seed_demo`
3. Ouvrir 3 onglets : `/` (accueil), `/crm/` (dashboard), `/relances/`
4. Préparer un prospect fictif : *« Agence marketing à Antananarivo, prospects WhatsApp traités à la main, budget 1 500-5 000 $, démarrage sous 1 mois »*

## Script minute par minute

### [0:00-0:30] Le problème
> « Aujourd'hui, les PME reçoivent des prospects par formulaire ou WhatsApp, puis les traitent à la main. Résultat : des retards, des oublis, et des prospects chauds qui refroidissent. Voici comment notre système change ça. »

### [0:30-1:10] La qualification IA (onglet `/qualification/`)
> « Un prospect remplit ce formulaire en moins de 2 minutes. Notre agent IA pose 3 questions — budget, délai, taille — puis analyse la demande. » *(remplir le formulaire fictif, cliquer Analyser)*
> « En quelques secondes : score 82 sur 100, priorité 🔥 Chaud, résumé clair et prochaine action recommandée pour le commercial. Aucune donnée perdue, tout est centralisé. » *(montrer `/merci/<id>/`)*

### [1:10-1:50] Le CRM (onglet `/crm/`)
> « Côté commercial, tout est visible : tableau de bord avec les prospects chauds en premier, filtres par statut et priorité, fiche complète avec le résumé IA. » *(montrer dashboard + ouvrir une fiche prospect)*
> « Le commercial change le statut, planifie une relance — elle apparaît dans la liste des relances, avec alerte si elle est en retard. Fini les relances oubliées. » *(montrer fiche + `/relances/`)*

### [1:50-2:20] L'automatisation (terminal + n8n)
> « Pendant ce temps, le commercial a été notifié par email — on le voit ici dans le terminal — et le prospect a reçu sa confirmation. » *(montrer le terminal)*
> « Et avec n8n, chaque nouveau prospect déclenche automatiquement une alerte Slack pour les prospects chauds et un journal Google Sheets. » *(montrer le workflow n8n importé)*

### [2:20-2:50] Conclusion + appel à l'action
> « En résumé : moins de tâches manuelles, meilleur suivi des prospects, relances jamais oubliées. Nous déployons ce système pour les agences, e-commerce et PME — en France, en Belgique et à Madagascar. Contactez-nous pour une démonstration personnalisée avec vos propres données. »

## Captures à prévoir (si pas de vidéo)

1. Accueil + formulaire rempli
2. Page `/merci/` avec score et priorité
3. Dashboard `/crm/` avec prospects démo
4. Fiche prospect avec résumé IA
5. Liste `/relances/` avec relance en retard
6. Workflow n8n (vue graphe)
7. Terminal avec email de notification

## Points à ne pas promettre

- Ne pas garantir un nombre de prospects ou un revenu.
- Préciser que l'email/Slack/Sheets sont configurables selon les outils du client.
- Mentionner la validation humaine pour les actions sensibles (envoi, paiement).
