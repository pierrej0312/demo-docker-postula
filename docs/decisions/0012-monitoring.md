# 0012 · Le monitoring : Prometheus et Grafana

Date : 22/12/2026 · Statut : accepté

## Contexte
On veut voir l'API vivre (trafic, durées, erreurs) sans ajouter de service payant, et retrouver le même tableau de bord sur chaque poste, sans clic.

## Décision
- L'API expose ses métriques sur /metrics avec prometheus-fastapi-instrumentator. /metrics et /sante sont exclus des mesures (le healthcheck appelle /sante toutes les 10 secondes). Les adresses inconnues sont regroupées sous le handler « none » : une seule série, mais les rafales de 404 (scans) restent visibles.
- Prometheus (prom/prometheus:v3) lit api:8000/metrics toutes les 15 secondes et garde 7 jours d'historique (volume prometheus-data).
- Grafana (grafana/grafana) est provisionné au démarrage : la source de données (uid prometheus) et le tableau de bord « Postula · API » sont des fichiers du dépôt (monitoring/grafana). Le compte administrateur vient du .env.
- Prometheus et Grafana sont uniquement sur le réseau monitoring, avec l'API. Ils ne voient ni la base ni Keycloak. Profil monitoring.
- En production, nginx répond 404 sur /api/metrics : seul Prometheus lit les métriques, par le réseau monitoring. /metrics n'est pas dans l'OpenAPI.

## Conséquences
- Les métriques ne contiennent ni identifiant ni contenu saisi (test T-05 C3) : on n'ajoute jamais une étiquette tirée d'une donnée utilisateur.
- Après un ajout de dépendance Python : `docker compose up -d --build --renew-anon-volumes api` (le volume anonyme /app/.venv garderait l'ancien environnement).
- Un tableau de bord modifié dans l'interface de Grafana n'est pas enregistré (allowUiUpdates: false) : on modifie le fichier JSON du dépôt.
- Les métriques de PostgreSQL (un exporter) viendront avec T-01.
