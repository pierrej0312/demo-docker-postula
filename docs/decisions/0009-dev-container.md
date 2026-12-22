# 0009 · Coder dans un dev container

Date : 22/12/2026 · Statut : accepté

## Contexte
Les postes de formation ne permettent pas d'installer Python, uv ou Node sans l'IT, et les versions diffèrent d'un poste à l'autre.

## Décision
Un dev container décrit dans .devcontainer/ : une image de dev Python 3.12 avec uv copié depuis son image, Node ajouté par une feature, les extensions installées automatiquement. Le service dev s'ajoute au compose commun (compose.yaml + .devcontainer/compose.devcontainer.yaml) et ne démarre que db, db-setup, Ollama et lui-même. L'environnement Python vit dans le conteneur (UV_PROJECT_ENVIRONMENT), hors du dossier partagé avec Windows.

## Conséquences
- Seuls Docker Desktop, VS Code et l'extension Dev Containers sont nécessaires sur le poste.
- Dans le dev container, pas de commande docker : on lance les outils directement (`uv run pytest`), et les commandes docker se tapent dans un terminal Windows.
- Une adresse dépend de l'endroit d'où l'on appelle : Ollama est `ollama:11434` depuis le dev container, `localhost:11435` depuis Windows.
- Les extensions et la configuration de Continue ne suivent pas depuis Windows : elles se configurent dans le conteneur.
- Pas de forwardPorts : les services api et web publient déjà 8000 et 4200 ; réserver ces ports dans VS Code empêchait le service web de démarrer (« port déjà utilisé »). VS Code relaie automatiquement un port quand un programme se met à écouter dans le conteneur.
- Le service dev n'étant pas dans compose.yaml, Compose le signale comme « orphelin » : ne jamais lancer --remove-orphans, et mettre COMPOSE_IGNORE_ORPHANS=true dans .env.
