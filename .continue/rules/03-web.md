---
name: Front
globs: "web/**"
---
# Front (Angular)
- Architecture core / shared / features (docs/decisions/0008-architecture-du-front.md). Les features reprennent les domaines de l'API : profils, offres, candidatures.
- src/app/core/ : ce qui existe une seule fois (connexion Keycloak, intercepteur qui ajoute le jeton, gardes de route, mise en page). Chargé uniquement par la configuration de l'application.
- src/app/shared/ : composants, pipes et directives réutilisables, sans appel à l'API.
- src/app/api/ : le client généré depuis l'OpenAPI de FastAPI. Ne jamais le modifier à la main : le régénérer.
- src/app/features/<domaine>/ : <domaine>.routes.ts (chargé à la demande), pages/ (composants routés, qui parlent au store), components/ (composants d'affichage : entrées et sorties seulement), <domaine>.store.ts (état en signals, appels au client de l'API).
- Une feature n'importe jamais une autre feature : ce qui est partagé va dans shared/ ou core/.
- Composants standalone et Angular Material pour toute l'interface : pas de CSS maison pour l'instant.
- Connexion par Keycloak uniquement (flux avec PKCE) : jamais de formulaire de mot de passe dans l'application.
- Tests : `npm test` dans web/. Un composant d'affichage se teste avec des entrées fixes ; une page, avec un store simulé.
