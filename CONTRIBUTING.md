# Comment on travaille

## Une story, du critère au commit
1. Prendre une story dans docs/backlog.md.
2. Écrire un test par critère (ou relire les propositions de l'agent Testeur contre le critère).
3. Lancer les tests : ils échouent. Commiter les tests seuls.
4. Demander le code à l'IA : « fais passer ces tests sans modifier les tests, et ne fais aucun commit ».
5. Vérifier, depuis la racine du dépôt (Git lit les chemins depuis le dossier courant) : les tests passent, `git diff <commit des tests> -- api/tests/` n'affiche rien, `git status --short` ne montre de `??` que dans le code, `git clean -n` ne montre rien d'inattendu. Astuce : `git tag tests-<story> <empreinte>` pour nommer le commit des tests.
6. Faire relire par les agents Relecteur et Sécurité ; décider pour chaque remarque.
7. Mettre à jour la documentation dans le même commit (passation, statut de la story).
8. Commiter. Pour reprendre avec un autre outil : « lis AGENTS.md et docs/passation.md, puis continue ».

## Commits
- Petits et fréquents : un commit pour les tests, un pour le code.
- Message en français, au présent : « US-01 : tests C1 à C3 », « US-01 : création du profil ».
- On ne commite que du code que l'on sait expliquer.

## L'IA dans ce projet
- Instructions : AGENTS.md à la racine, api/AGENTS.md et web/AGENTS.md (lus par Codex et Copilot) ; copies dans .continue/rules/ pour Continue.
- Agents : .github/agents/ (Relecteur, Testeur, Sécurité), en lecture seule.
- Quand une instruction change dans un AGENTS.md, recopier le changement dans .continue/rules/.
