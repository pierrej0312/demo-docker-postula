# 0001 · Un seul dépôt

Date : 21/12/2026 · Statut : accepté

## Contexte
L'API, le front, une éventuelle app mobile et la boîte Docker évoluent ensemble et se livrent ensemble.

## Décision
Un seul dépôt (monorepo) contient api/, web/, la configuration Docker et la documentation.

## Conséquences
- Un clone suffit pour tout lancer.
- Une story qui touche l'API et le front tient dans un seul commit.
- L'IA voit tout le contexte du projet.
