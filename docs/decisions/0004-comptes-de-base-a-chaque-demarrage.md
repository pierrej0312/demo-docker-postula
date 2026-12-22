# 0004 · Les comptes de base créés à chaque démarrage

Date : 21/12/2026 · Statut : accepté

## Contexte
Le script d'initialisation de l'image Postgres ne tourne que sur une base vide : un .env modifié ensuite cassait la connexion de n8n et de Keycloak.

## Décision
Un conteneur jetable db-setup tourne à chaque `docker compose up` : il crée ce qui manque et réaligne les mots de passe sur le .env. n8n et Keycloak attendent qu'il ait fini.

## Conséquences
- `docker compose up -d` suffit, même après un changement de mot de passe.
- Seul POSTGRES_PASSWORD reste figé à la création du volume.
