# 0005 · L'IA locale par défaut et la validation humaine

Date : 21/12/2026 · Statut : accepté

## Contexte
Les candidats sont des personnes en recherche d'emploi : leurs données sont personnelles, et une candidature envoyée par erreur ne se rattrape pas.

## Décision
Le texte est généré par Ollama, dans la boîte Docker. Aucune candidature ne part sans un clic de validation du candidat, et une seule candidature est possible par couple candidat-offre.

## Conséquences
- Le modèle local est moins fort qu'un service en ligne : les prompts doivent rester courts et précis.
- L'envoi est testé (refus 409 en cas de doublon ou de brouillon non validé).
