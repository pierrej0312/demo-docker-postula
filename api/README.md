# API Postula (FastAPI)

L'API de Postula. Le projet complet, la boîte Docker et la méthode de travail sont décrits dans le [README principal](../README.md).

## Lancer et tester (tout passe par le conteneur)

| Besoin | Commande (depuis la racine du dépôt) |
|---|---|
| Lancer l'API | `docker compose up -d api` |
| Lancer les tests | `docker compose run --rm api uv run pytest -q` |
| Vérifier le style | `docker compose run --rm api uv run ruff check .` |
| Ajouter une dépendance | `docker compose run --rm api uv add <paquet>`, puis `docker compose build api` |

Documentation interactive : http://localhost:8000/docs

## L'architecture

Verticale par domaine : un dossier par domaine dans `app/`, avec toujours les mêmes fichiers.

```text
app/
├── main.py            assemble les routeurs, sans logique
├── core/              commun : config.py, database.py, security.py
├── adapters/          l'extérieur : ollama.py, n8n.py
├── sante/router.py
└── profils/           router.py, schemas.py, service.py, repository.py, models.py
tests/
└── <domaine>/         test_service.py (règles, sans base) et test_router.py (API)
```

Les règles détaillées sont dans [AGENTS.md](AGENTS.md), et le choix expliqué dans [la décision 0007](../docs/decisions/0007-architecture-de-l-api.md).
