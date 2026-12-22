# Architecture

## Les services

| Service | Image | Rôle | Port sur le poste (dev) | Adresse interne | Profil |
|---|---|---|---|---|---|
| db | pgvector/pgvector:pg17 | PostgreSQL + vecteurs | aucun | db:5432 | toujours |
| db-setup | pgvector/pgvector:pg17 | Crée les comptes et les bases à chaque démarrage, puis s'arrête | aucun | - | toujours |
| ollama | ollama/ollama | IA locale (API, sans interface) | 11435 | ollama:11434 | toujours |
| ollama-model-init | ollama/ollama | Télécharge le modèle de chat, puis s'arrête | aucun | - | toujours |
| ollama-autocomplete-init | ollama/ollama | Télécharge le modèle d'autocomplétion, puis s'arrête | aucun | - | toujours |
| keycloak | quay.io/keycloak/keycloak:26.4.7 | Connexion (SSO) | 8080 | keycloak:8080 | auth |
| mailpit | axllent/mailpit:v1.27 | Faux serveur de mail (dev uniquement) | 8025 | mailpit:1025 (SMTP) | auth, auto |
| n8n | n8nio/n8n | Automatisations | 5678 | n8n:5678 | auto |
| api | construite depuis api/Dockerfile | API FastAPI | 8000 | api:8000 | toujours |
| prometheus | prom/prometheus:v3 | Collecte les métriques de l'API (api:8000/metrics) | 9090 | prometheus:9090 | monitoring |
| grafana | grafana/grafana | Tableaux de bord, provisionnés depuis monitoring/grafana | 3000 | grafana:3000 | monitoring |
| dev | construite depuis .devcontainer/Dockerfile | Le dev container : VS Code, Python, uv, Node (lancé par VS Code, pas par docker compose up) | aucun (ports 8000 et 4200 redirigés par VS Code) | - | dev container |
| web | construite depuis web/Dockerfile (étape dev : ng serve ; étape prod : nginx) | Front Angular, relaie /api vers api:8000 | 4200 (dev) | web:80 (prod) | toujours |

## Les réseaux
- backend : db, db-setup, ollama, keycloak, mailpit, n8n, api.
- frontend : web, api.
- monitoring : prometheus, grafana, api. Prometheus et Grafana ne voient ni la base ni Keycloak.
Le front n'est jamais sur le réseau backend : il ne peut pas joindre la base.

## Les comptes PostgreSQL
Un compte et une base par service : postula (application), n8n, keycloak. Le compte administrateur ne sert qu'à db-setup.

## Les données (volumes)
- db-data : les bases PostgreSQL.
- ollama-data : les modèles téléchargés.
- n8n-data : les données locales de n8n.
- prometheus-data : l'historique des métriques (7 jours).
- grafana-data : la base interne de Grafana (le tableau de bord, lui, vient du dépôt).

## L'ordre de démarrage
db (healthy) → db-setup (terminé) → n8n, keycloak, api et dev. ollama (healthy) → ollama-model-init → ollama-autocomplete-init. mailpit (healthy) → keycloak en dev. prometheus (healthy) → grafana.

## L'architecture logicielle

Les choix et leurs raisons : docs/decisions/0007-architecture-de-l-api.md et docs/decisions/0008-architecture-du-front.md.

### L'API : verticale par domaine

```text
api/app/
├── main.py            assemble les routeurs, sans logique
├── core/              commun : config.py, database.py, security.py
├── adapters/          l'extérieur : ollama.py, n8n.py
├── sante/router.py
├── profils/           router.py, schemas.py, service.py, repository.py, models.py
└── candidatures/      les mêmes fichiers, plus ports.py (le Protocol de l'IA et de l'envoi)
```

```mermaid
flowchart LR
    router["router.py"] --> service["service.py"]
    service --> repo["repository.py"]
    repo --> models["models.py"]
    service --> port["ports.py<br/>Protocol"]
    adapter["adapters/ollama.py<br/>adapters/n8n.py"] -. implémente .-> port
```

### Le front : core / shared / features

```text
web/src/app/
├── app.config.ts, app.routes.ts
├── core/              auth (Keycloak), intercepteur du jeton, gardes, mise en page
├── shared/            composants, pipes et directives réutilisables
├── api/               client généré depuis l'OpenAPI (ne pas modifier)
└── features/
    ├── profils/       profils.routes.ts, pages/, components/, profils.store.ts
    ├── offres/
    └── candidatures/
```

Les features du front portent les mêmes noms que les domaines de l'API. Une feature n'importe jamais une autre feature.

## Les fichiers compose
- compose.yaml : le commun, sans rien de propre à un environnement.
- compose.override.yaml : le poste de dev (ports sur 127.0.0.1, Mailpit, comptes de démo), chargé automatiquement.
- compose.prod.yaml : staging et prod, avec `docker compose --env-file .env.prod -f compose.yaml -f compose.prod.yaml up -d`.

## Le dev container
Décrit dans .devcontainer/ (docs/decisions/0009-dev-container.md) : devcontainer.json (services à lancer, extensions, commande après création), compose.devcontainer.yaml (le service dev, le dépôt monté dans /workspace), Dockerfile (image de dev Python 3.12 + uv). Le service dev rejoint backend et frontend : il appelle db:5432 et ollama:11434 par leur nom.

