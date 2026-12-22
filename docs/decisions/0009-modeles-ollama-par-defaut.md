# 0009 · Modèles Ollama par défaut

Date : 22/12/2026 · Statut : accepté

## Contexte
L'environnement de développement utilise Ollama pour le chat et l'autocomplétion Continue.

## Décision
Compose télécharge par défaut `qwen2.5:3b` pour le chat puis `qwen2.5-coder:1.5b` pour l'autocomplétion. Le second modèle est configurable via `OLLAMA_AUTOCOMPLETE_MODEL`; les développeurs peuvent télécharger d'autres modèles à la demande.

## Conséquences
- Le premier démarrage télécharge les deux modèles dans le volume persistant Ollama.
- Les modèles supplémentaires ne sont pas téléchargés automatiquement.
