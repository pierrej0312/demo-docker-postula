# Passation · 22/12/2026 (remplacé à chaque fin de tâche, 15 lignes au plus)
## Fait
- US-01 C1 à C7 : app/profils (schéma, service, dépôt en mémoire, route /profils/moi) et app/core/security.py (401 tant que US-08 n'est pas faite). Règles d'entrée dans ProfilEntree.
- Ménage : api/main.py et api/tests/sante/router.py supprimés.
- Docs : trois niveaux de tests (décision 0011), règles et garde-fous plutôt que CRUD, T-07 sécurité, US-08 C5 à C7.
## En cours
- Tests US-01 : 19 passent. Ruff échoue sur EXE002; le sandbox refuse la modification des permissions de `api/tests/sante/test_sante.py`.
## Prochaine étape
- Mettre à jour la politique du sandbox pour autoriser le changement de mode de `api/tests/sante/test_sante.py`, puis relancer Ruff. Ensuite T-07 C1, puis T-01.
## Pièges
- Les imports de l'API commencent toujours par app. (python.analysis.extraPaths vaut ./api, jamais ./api/app).
- L'agent Copilot ne peut pas lancer pytest dans son bac à sable : relancer les tests et Ruff soi-même avant de commiter.
- APP_DB_USER doit être différent de POSTGRES_USER. Fins de ligne LF pour tout ce qui tourne sous Linux.
- Un conteneur qui tourne en root (api, tant que T-07 C4 n'est pas fait) laisse dans le dossier monté des fichiers que vscode ne peut plus modifier : sudo chown -R vscode:vscode /workspace. Les commandes uv se lancent dans le dev container, pas avec docker compose run api. git diff -- api/tests/ se lance depuis la racine du dépôt. Dans le dev container : pas de docker ; Ollama = ollama:11434.
