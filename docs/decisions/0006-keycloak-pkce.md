# 0006 · La connexion par Keycloak avec PKCE

Date : 21/12/2026 · Statut : accepté

## Contexte
Le front et l'API doivent partager les mêmes comptes, sans que l'application ne manipule les mots de passe.

## Décision
Keycloak gère les comptes. Le front utilise un client public avec PKCE ; la connexion directe par mot de passe est désactivée. L'API vérifie le jeton reçu.

## Conséquences
- Le realm est versionné dans keycloak/realms/ (dev avec comptes de démo, prod sans).
- L'émetteur du jeton est l'adresse vue par le navigateur ; l'API doit la connaître pour valider le jeton.
