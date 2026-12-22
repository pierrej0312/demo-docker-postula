# 0003 · Un compose commun et un fichier par environnement

Date : 21/12/2026 · Statut : accepté

## Contexte
Le dev et la prod ne diffèrent pas seulement par des valeurs : services présents (Mailpit), commande de Keycloak, ports publiés.

## Décision
compose.yaml contient le commun, compose.override.yaml le poste de dev (chargé automatiquement), compose.prod.yaml la prod. Les valeurs viennent du fichier .env de chaque environnement.

## Conséquences
- En dev, `docker compose up -d` suffit.
- En prod : `docker compose --env-file .env.prod -f compose.yaml -f compose.prod.yaml up -d`.
- `docker compose config` montre le résultat de la fusion.
