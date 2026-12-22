# Passation · 22/12/2026, fin de session (remplacé à chaque fin de tâche, 15 lignes au plus)

## Fait
- Boîte Docker : db + db-setup, Ollama + modèles chat et autocomplétion, Keycloak, Mailpit, n8n.
- Ports publiés configurés par `.env`; ports internes Docker inchangés.
- Documentation et instructions de l'IA en place (AGENTS.md, docs/, agents).

## En cours
- Rien.

## Prochaine étape
- US-01 : écrire les tests C1 à C3, les commiter, puis faire coder l'API (service api à ajouter au compose).

## Pièges
- APP_DB_USER doit être différent de POSTGRES_USER.
- Fichiers lus sous Linux : fins de ligne LF.
