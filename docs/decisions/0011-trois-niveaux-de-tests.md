# 0011 · Trois niveaux de tests

Date : 22/12/2026 · Statut : accepté

## Contexte
Le code est écrit par une IA, en TDD : les tests sont le contrat, écrits et commités avant le code, et l'IA ne les modifie pas. Il faut une boucle rapide pendant le développement, et la preuve que la boîte Docker fonctionne une fois assemblée.

## Décision
| Niveau | Ce qu'il prouve | Où | Outil |
|---|---|---|---|
| Unitaire | Une règle métier, seule | api : tests/<domaine>/test_service.py (faux dépôt, faux adaptateurs). web : fichiers *.spec.ts | pytest ; Vitest (ng test, jsdom) |
| Intégration | Des pièces réelles branchées ensemble | api : tests/<domaine>/test_router.py (vraie application FastAPI, TestClient, dépendances remplacées) et tests/<domaine>/test_repository.py (vrai Postgres jetable, marqueur integration) | pytest, service db-test (profil test) |
| E2E | Un parcours utilisateur, dans un vrai navigateur, sur toute la boîte | e2e/ à la racine | Playwright, service e2e (profil e2e) |

- On teste des règles métier et des garde-fous, pas le framework. Un test doit pouvoir échouer à cause d'une erreur de logique de Postula : une transition de statut interdite, un envoi en double, l'accès aux données d'un autre, un champ que le client n'a pas le droit d'imposer, une entrée trop longue. Un test qui vérifie seulement qu'un enregistrement se relit, que FastAPI renvoie du JSON ou qu'HttpClient appelle une URL ne prouve rien sur Postula : on ne l'écrit pas.
- Pyramide : beaucoup de tests unitaires, quelques tests d'intégration, une poignée de tests E2E (un par parcours critique).
- Chaque critère d'acceptation d'une story a au moins un test, au niveau le plus bas qui suffit à le prouver. Les critères de sécurité (un candidat ne voit pas les données d'un autre) sont prouvés en unitaire et en intégration.
- Les tests d'intégration ne tournent jamais contre la base de développement : la base de test est jetable (tmpfs, aucun volume).
- Ce qui est extérieur (Ollama, n8n, Keycloak) reste derrière un port : faux en unitaire ; l'adaptateur réel est testé à part.
- E2E : la version de @playwright/test est identique au tag de l'image mcr.microsoft.com/playwright, qui contient les navigateurs.

## Calendrier
- US-01 : unitaires (service) et intégration HTTP (route).
- T-01 : intégration avec la base (dépôt SQLAlchemy, service db-test).
- Après US-08 et le premier écran : premier test E2E (connexion puis profil).
- T-04 : les trois niveaux dans la CI.

## Point ouvert
E2E et Keycloak : le navigateur du conteneur e2e doit joindre les mêmes adresses qu'un utilisateur, y compris les redirections vers Keycloak. À régler et à tester au moment du premier test E2E.

## Conséquences
- Boucle rapide pendant le développement : `uv run pytest -m "not integration"` ; tout le reste avant un commit et dans la CI.
- Un test E2E qui échoue sans test unitaire ou d'intégration en échec signale un problème d'assemblage (réseau, variables, proxy) : on le diagnostique dans Docker, pas dans le code métier.
