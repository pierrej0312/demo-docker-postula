# 0010 · Ports hôte configurés dans .env

Date : 22/12/2026 · Statut : accepté

## Contexte
Les ports publiés par Docker peuvent être déjà utilisés sur le poste du développeur.

## Décision
Les ports hôte et les URL locales associées sont définis dans `.env`. Les ports internes aux conteneurs et les transferts VS Code restent fixes.

## Conséquences
- Les variables de port hôte sont requises par Compose et documentées dans `.env.example`.
- Changer un port hôte ne modifie pas le port d'écoute interne du service.
