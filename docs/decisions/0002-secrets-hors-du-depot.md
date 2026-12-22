# 0002 · Les secrets hors du dépôt

Date : 21/12/2026 · Statut : accepté

## Contexte
Le projet utilise des mots de passe (bases, Keycloak, n8n) qui ne doivent jamais être publiés.

## Décision
Les secrets vivent dans .env (dev) et .env.prod (serveur), ignorés par Git. Des fichiers .env.example et .env.prod.example, commités, donnent la liste des variables avec des valeurs factices.

## Conséquences
- Un nouveau développeur copie .env.example en .env et remplit les valeurs.
- Un secret commité par erreur doit être changé : il reste dans l'historique Git.
