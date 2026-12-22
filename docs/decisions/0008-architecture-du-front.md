# 0008 · L'architecture du front : core / shared / features

Date : 21/12/2026 · Statut : accepté

## Contexte
Le front doit rester lisible quand les écrans se multiplient, et une story doit pouvoir se coder sans parcourir toute l'application.

## Décision
Trois zones dans src/app/ :
- core/ : ce qui n'existe qu'une fois (connexion Keycloak, intercepteur du jeton, gardes, mise en page) ;
- shared/ : ce qui se réutilise partout, sans appel à l'API ;
- features/ : un dossier par domaine, les mêmes que l'API (profils, offres, candidatures), chargé à la demande.
Dans une feature : pages/ (composants routés), components/ (affichage pur), un store en signals qui appelle le client de l'API généré depuis l'OpenAPI.

## Conséquences
- Le front et l'API ont les mêmes domaines : une story « profils » touche api/app/profils/ et web/src/app/features/profils/.
- Une feature n'importe jamais une autre feature.
- Le client de l'API est régénéré, jamais écrit à la main : le front suit l'API automatiquement.
