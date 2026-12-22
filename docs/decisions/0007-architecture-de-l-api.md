# 0007 · L'architecture de l'API : verticale par domaine, l'extérieur derrière des ports

Date : 21/12/2026 · Statut : accepté

## Contexte
Trois styles étaient possibles :

| Style | Principe | Point fort | Point faible |
|---|---|---|---|
| Multicouche | Des dossiers techniques globaux : tous les routeurs, tous les services, tous les dépôts | Simple, très connu | Une story traverse tous les dossiers ; les domaines se mélangent quand le projet grandit |
| Hexagonale (ports et adaptateurs) | Le métier au centre ; tout l'extérieur (base, web, services) passe par des interfaces | Métier testable et indépendant des outils | Beaucoup de fichiers et d'abstractions pour des opérations simples |
| Verticale (par fonctionnalité) | Un dossier par domaine contient tout ce qui le concerne | Une story = un dossier ; peu de fichiers à lire, pour l'humain comme pour l'IA | Il faut des règles communes pour éviter les doublons |

## Décision
Architecture verticale : un dossier par domaine dans app/ (sante, profils, offres, candidatures), avec des couches légères à l'intérieur (router → service → repository → models). On emprunte à l'hexagonale une seule idée, là où elle rapporte : ce qui est hors de notre contrôle (Ollama, n8n, Keycloak) est derrière un port, un Protocol Python, implémenté dans app/adapters/.

## Conséquences
- Une story touche en général un seul dossier.
- Les règles métier se testent sans base, sans IA et sans réseau, avec de faux dépôts et de faux adaptateurs.
- Changer de modèle d'IA ou d'outil d'envoi ne touche qu'un adaptateur.
- Un domaine n'importe pas les fichiers internes d'un autre : il passe par son service.
