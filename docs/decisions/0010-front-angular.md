# 0010 · Le front : Angular, Material, Tailwind et SCSS séparés

Date : 22/12/2026 · Statut : accepté

## Contexte
Le front doit être rapide à monter (composants prêts à l'emploi), personnalisable plus tard (thème), gratuit pour des stagiaires, et lancé dans Docker comme le reste.

## Décision
- Angular Material pour les composants : licence libre, sans clé ni compte (PrimeNG écarté : clé de licence obligatoire depuis la v22, éligibilité incertaine pour un projet de formation).
- Tailwind pour la mise en page, dans les templates. Tailwind est chargé par src/tailwind.css (CSS pur, traité par PostCSS) ; le SCSS reste dans src/styles.scss pour le thème Material, qui demande Sass. Les deux sont déclarés dans angular.json (styles), Tailwind d'abord : Sass ne lit jamais Tailwind, comme le recommande Tailwind.
- Un Dockerfile à plusieurs étapes : dev (ng serve, code monté, rechargement par interrogation), build, prod (nginx qui sert les fichiers construits). Le compose choisit l'étape avec target.
- Le front appelle /api/... : relayé vers api:8000 par proxy.conf.json en dev et par nginx en prod. Le front reste sur le réseau frontend.

## Conséquences
- Pas de CORS à configurer, pas d'adresse d'API en dur dans le front.
- Après un ajout de dépendance npm : `docker compose up -d --build --renew-anon-volumes web` (le volume anonyme /app/node_modules garderait sinon les anciennes dépendances).
- Tailwind range ses classes et sa remise à zéro (Preflight) dans des couches CSS : les styles hors couche (composants, Material) l'emportent. Preflight ne casse donc pas Material, mais une classe Tailwind ne peut pas modifier l'intérieur d'un composant Material : on passe par le thème.
