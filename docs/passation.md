# Passation · 22/12/2026 (remplacé à chaque fin de tâche, 15 lignes au plus)
## Fait
- US-01 C1 à C7 : profil (dépôt en mémoire), route /profils/moi, règles d'entrée dans ProfilEntree.
- T-05 : /metrics (prometheus-fastapi-instrumentator), Prometheus, Grafana provisionné (dossier Postula), 404 nginx sur /api/metrics en prod. Décision 0012.
## En cours
- Rien. À vérifier au premier lancement de prod : /api/metrics répond 404.
## Prochaine étape
- T-07 C1 : règles S de Ruff dans api/pyproject.toml (S101 permis dans tests/). Puis T-01 : SQLAlchemy, Alembic, service migrate, base de test db-test, exporter PostgreSQL.
## Pièges
- Imports de l'API : toujours app. (python.analysis.extraPaths vaut ./api). Après un ajout de dépendance : docker compose up -d --build --renew-anon-volumes api.
- L'agent Copilot ne peut pas lancer pytest dans son bac à sable : relancer les tests et Ruff soi-même avant de commiter.
- Un conteneur root (api, tant que T-07 C4 n'est pas fait) laisse des fichiers que vscode ne peut plus modifier : sudo chown -R vscode:vscode /workspace. Les commandes uv se lancent dans le dev container.
- APP_DB_USER différent de POSTGRES_USER. Fins de ligne LF. Dans le dev container : pas de docker ; Ollama = ollama:11434.
