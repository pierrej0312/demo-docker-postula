---
name: API
globs: "api/**"
---
# API (FastAPI)
- Python 3.12, uv, pytest, Ruff. Dans le dev container (cas normal) : `cd api && uv run pytest -q`, `uv run ruff check .`, `uv add <paquet>`. Depuis Windows : `docker compose run --rm api uv run pytest -q`, et après un ajout de dépendance `docker compose build api`.
- Architecture verticale par domaine (docs/decisions/0007-architecture-de-l-api.md) : app/<domaine>/ contient router.py (HTTP seulement), schemas.py (Pydantic), service.py (règles métier, sans FastAPI ni SQL), repository.py (accès base), models.py (tables). Le commun va dans app/core/. app/main.py assemble les routeurs, sans logique.
- Les dépendances vont dans un seul sens : router → service → repository → models. Un domaine n'importe pas les fichiers internes d'un autre domaine : il passe par son service.
- L'extérieur (Ollama, n8n, Keycloak) est derrière un port : un Protocol Python dans ports.py du domaine qui en a besoin, implémenté dans app/adapters/. Le service ne connaît que le port ; les tests lui donnent une fausse implémentation.
- Les tests suivent la même arborescence : tests/<domaine>/test_service.py (unitaires : règles, faux dépôt et faux adaptateurs), tests/<domaine>/test_router.py (intégration HTTP : TestClient, dépendances remplacées) et, à partir de T-01, tests/<domaine>/test_repository.py (intégration avec la base de test, marqueur `integration`). Boucle rapide : `uv run pytest -m "not integration"`.
- Le schéma de la base change uniquement par une migration Alembic, jamais à la main.
- Une date ou une heure arrive en paramètre : jamais datetime.now() dans le code métier.
- Chaque route protégée vérifie le jeton Keycloak ; un candidat n'accède qu'à ses propres données.
- Erreurs : 404 si la ressource n'existe pas ou n'appartient pas au candidat, 409 si l'action a déjà été faite (candidature déjà envoyée).
