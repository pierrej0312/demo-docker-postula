---
name: Projet
alwaysApply: true
---
# Projet
Postula : plateforme qui aide un chercheur d'emploi à préparer et suivre ses candidatures. L'IA rédige un brouillon, le candidat valide : rien ne part sans son clic.
Où en est le travail : docs/passation.md. Périmètre : docs/projet.md. Mots du métier : docs/glossaire.md.

# Stack
API FastAPI (api/), front Angular + Angular Material (web/), PostgreSQL 17 + pgvector, Keycloak, n8n, Ollama, Mailpit. Tout tourne dans Docker (compose.yaml + compose.override.yaml).

# Commandes
- Tout lancer : `docker compose up -d` ; état : `docker compose ps -a` ; logs : `docker compose logs <service>`
- Dans le dev container (.devcontainer/) : pas de commande docker ; on lance les outils directement (voir api/AGENTS.md).
- Règles propres à l'API : api/AGENTS.md. Au front : web/AGENTS.md.

# Règles communes
- Une story à la fois, prise dans docs/backlog.md, avec ses critères Étant donné / Quand / Alors.
- Le test d'abord : le test est écrit et commité avant le code. Trois niveaux (unitaire, intégration, E2E) : voir docs/decisions/0011-trois-niveaux-de-tests.md.
- Les tests portent sur des règles métier et des garde-fous (statuts, doublons, droits d'accès, champs imposés par le client, tailles), jamais sur le simple CRUD ni sur le fonctionnement de FastAPI ou d'HttpClient.
- Données personnelles : jamais de vraies données, uniquement des seeds fictifs.

# Interdits
- Ne jamais modifier un fichier de tests pour faire passer un test.
- Aucun secret dans le code, les Dockerfile ou les fichiers compose : tout passe par .env.
- Ne jamais envoyer un mail ailleurs que vers Mailpit en dev.
- N'ajouter aucune dépendance et aucun service Docker sans le demander.

# Documentation
- Lis seulement ce qui sert à la tâche : docs/passation.md, la story, puis les fichiers qu'elle cite.
- En fin de tâche : remplace docs/passation.md (15 lignes au plus), mets à jour le statut de la story, ajoute une décision dans docs/decisions/ seulement si un choix technique a été fait.
- Écris court : des listes, rien qui soit déjà écrit ailleurs.

# Avant de répondre
Si une règle métier manque, pose la question au lieu de la deviner. Réponds en français.