# Passation · 22/12/2026 (remplacé à chaque fin de tâche, 15 lignes au plus)
## Fait
- Boîte Docker : db + db-setup, Ollama (chat et autocomplétion), Keycloak, Mailpit, n8n.
- Dev container (.devcontainer/) : Python, uv, Node, base et Ollama joints par leur nom.
- API : route /sante en TDD (test commité, code écrit par l'IA sans toucher au test).
## En cours
- Ménage : api/main.py (ancien « Hello World ») et api/tests/sante/router.py (copie du routeur, pas un test) à supprimer.
## Prochaine étape
- US-01 : écrire les tests C1 à C3, les commiter, puis faire coder l'API.
## Pièges
- APP_DB_USER doit être différent de POSTGRES_USER.
- Fins de ligne LF pour tout ce qui tourne sous Linux.
- git diff -- api/tests/ se lance depuis la racine du dépôt.
- Dans le dev container : pas de docker ; Ollama = ollama:11434.
