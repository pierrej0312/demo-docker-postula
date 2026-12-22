# Backlog

Une story = une fonctionnalité visible par un utilisateur, avec ses critères Étant donné / Quand / Alors. Chaque critère devient au moins un test, écrit et commité avant le code. Les stories techniques (T-xx) n'ont pas d'utilisateur, mais une preuve vérifiable.
Statuts : à faire, en cours, fait. Données des exemples : comptes et offres fictifs des seeds.

## Ordre de construction

1. Socle : T-01 migrations, US-08 connexion.
2. Profil et offres : US-01, T-02 seeds, US-02, US-09, US-10.
3. Candidatures : US-03 brouillon, US-11 validation, T-03 workflow n8n, US-04 envoi, US-05 suivi, US-12 réponse.
4. Données personnelles : US-06.
5. À tout moment : T-04 CI, T-05 monitoring, T-06 client Angular généré, T-07 sécurité.
6. Options : US-07 RAG, US-13 app mobile.

Déjà fait : la route /sante (socle de l'API, en TDD) et US-01 (profil, dépôt en mémoire en attendant T-01).

---

## Socle

### T-01 · Migrations Alembic (à faire)
Le schéma de la base évolue par des migrations versionnées, jamais à la main.
- C1 · Étant donné une base vide, quand le conteneur migrate s'exécute au démarrage, alors toutes les tables existent et la version Alembic est la dernière.
- C2 · Étant donné une base déjà à jour, quand migrate s'exécute à nouveau, alors il ne fait rien et se termine sans erreur (Exited (0)).
- C3 · Étant donné une migration en erreur, quand migrate s'exécute, alors il s'arrête en Exited (1) et l'API ne démarre pas.

### US-08 · Me connecter et me déconnecter (à faire)
En tant que candidat, je veux me connecter avec mon compte, afin d'accéder à mes données et à elles seules.
- C1 · Étant donné un visiteur non connecté, quand il ouvre une page protégée du front, alors il est redirigé vers la page de connexion de Keycloak.
- C2 · Étant donné Camille qui se connecte, quand Keycloak la renvoie vers le front, alors elle arrive sur la page qu'elle avait demandée.
- C3 · Étant donné une requête à une route protégée de l'API sans jeton, ou avec un jeton expiré, quand elle arrive, alors l'API répond 401.
- C4 · Étant donné Camille connectée, quand elle clique sur Se déconnecter, alors sa session Keycloak est fermée et elle revient à l'accueil.
- C5 · Étant donné un jeton non signé, ou signé avec une autre clé que celle du realm, quand il arrive à une route protégée, alors l'API répond 401.
- C6 · Étant donné un jeton émis par un autre émetteur (autre realm ou autre serveur), quand il arrive, alors l'API répond 401.
- C7 · Étant donné un jeton destiné à un autre client (audience différente), quand il arrive, alors l'API répond 401.
- Les tests de C3, C5, C6 et C7 fabriquent leurs jetons avec une clé générée localement : ils n'appellent pas Keycloak.

## Profil et offres

### US-01 · Créer mon profil (fait)
En tant que candidat, je veux renseigner mon métier visé et mes compétences, afin de recevoir des offres qui me correspondent.
- C1 · Étant donné un candidat connecté sans profil, quand il enregistre « Développeur Python » et trois compétences, alors son profil est créé et réaffiché tel quel.
- C2 · Étant donné un profil sans métier visé, quand le candidat l'enregistre, alors l'API répond 422 et rien n'est enregistré.
- C3 · Étant donné deux candidats, quand l'un demande le profil de l'autre, alors l'API répond 404.
- C4 · Étant donné un profil envoyé avec un champ que le client n'a pas le droit d'imposer (par exemple candidat_id), quand il est enregistré, alors l'API répond 422 et aucun profil n'est modifié. L'identité vient uniquement du jeton.
- C5 · Étant donné les compétences « Python », « python » et « SQL » (avec des espaces autour), quand le profil est enregistré, alors les espaces sont retirés et les doublons supprimés sans tenir compte de la casse, en gardant la première écriture et l'ordre : « Python », « SQL ».
- C6 · Étant donné un métier visé de plus de 100 caractères, plus de 20 compétences ou une compétence de plus de 50 caractères, quand le profil est enregistré, alors l'API répond 422. Le profil sera injecté dans le prompt de l'IA (US-03) : une entrée bornée limite le coût en tokens et la place pour une injection de prompt.
- C7 · Étant donné un candidat qui a déjà un profil, quand il en enregistre un nouveau, alors l'ancien est remplacé : un candidat a un seul profil.

### T-02 · Seeds de démonstration (à faire)
Des données fictives chargées au démarrage, pour développer et faire la démo sans saisie.
- C1 · Étant donné une base vide, quand les seeds s'exécutent, alors 5 offres existent, dont 2 pour « Développeur Python », et Camille a un profil « Développeur Python ».
- C2 · Étant donné des seeds déjà chargés, quand ils s'exécutent à nouveau, alors aucune donnée n'est dupliquée.
- C3 · Aucune donnée personnelle réelle : noms, entreprises et adresses sont inventés.

### US-02 · Voir les offres de mon métier (à faire)
En tant que candidat, je veux voir les offres de mon métier visé, afin de choisir où postuler.
- C1 · Étant donné 5 offres dont 2 pour « Développeur Python », quand Camille (métier visé : Développeur Python) ouvre la liste, alors elle voit exactement ces 2 offres, la plus récente en premier.
- C2 · Étant donné aucune offre pour son métier, quand elle ouvre la liste, alors elle voit « Aucune offre pour l'instant », pas une erreur.

### US-09 · Voir le détail d'une offre (à faire)
En tant que candidat, je veux lire une offre en entier, afin de décider si je postule.
- C1 · Étant donné une offre existante, quand Camille l'ouvre, alors elle voit son titre, l'entreprise, le lieu, la description et la date de publication.
- C2 · Étant donné un identifiant d'offre qui n'existe pas, quand on le demande, alors l'API répond 404 et le front affiche « Offre introuvable ».

### US-10 · Gérer les offres (administrateur) (à faire)
En tant qu'administrateur, je veux créer et modifier des offres, afin d'alimenter la démonstration.
- C1 · Étant donné un administrateur connecté, quand il crée une offre « Développeur Python » complète, alors elle apparaît dans la liste de Camille.
- C2 · Étant donné un candidat connecté, quand il tente de créer une offre, alors l'API répond 403 et rien n'est créé.
- C3 · Étant donné une offre sans titre, quand l'administrateur l'enregistre, alors l'API répond 422.

## Candidatures

### US-03 · Générer un brouillon de lettre avec l'IA locale (à faire · à caler avec le cours « Intégrer un LLM »)
En tant que candidat, je veux un premier jet de lettre adapté à l'offre, afin de gagner du temps sans écrire à partir de rien.
- C1 · Étant donné Camille avec un profil et l'offre 42, quand elle demande un brouillon, alors une candidature au statut « brouillon » est créée, avec un texte qui cite le titre de l'offre.
- C2 · Étant donné Ollama indisponible, quand elle demande un brouillon, alors l'API répond 503 avec « IA indisponible, réessayez plus tard » et rien n'est créé.
- C3 · Les tests remplacent l'IA par un faux adaptateur : aucun test n'appelle Ollama.

### US-11 · Modifier et valider mon brouillon (à faire)
En tant que candidat, je veux relire et corriger le brouillon, puis le valider, afin que rien ne parte sans mon accord.
- C1 · Étant donné un brouillon de Camille, quand elle modifie le texte, alors la nouvelle version est enregistrée.
- C2 · Étant donné un brouillon, quand Camille le valide, alors la candidature passe au statut « validée » et le texte ne peut plus être modifié (une modification répond 409).
- C3 · Étant donné le brouillon d'un autre candidat, quand Camille tente de le lire ou de le modifier, alors l'API répond 404.

### T-03 · Workflow n8n d'envoi importé au démarrage (à faire)
- C1 · Étant donné une installation neuve, quand la boîte démarre, alors le workflow d'envoi existe dans n8n, sans création manuelle.
- C2 · En dev, le workflow envoie vers Mailpit (mailpit:1025), jamais vers un vrai serveur.

### US-04 · Envoyer une candidature validée (à faire)
En tant que candidat, je veux envoyer une candidature que j'ai validée, afin de postuler sans risque d'envoi en double.
- C1 · Étant donné une candidature validée pour l'offre 42, quand Camille clique sur Envoyer, alors un seul mail arrive dans Mailpit et la candidature passe au statut « envoyée ».
- C2 · Étant donné une candidature déjà envoyée pour l'offre 42, quand Camille clique à nouveau sur Envoyer, alors l'API répond 409 et aucun mail n'est envoyé.
- C3 · Étant donné un brouillon non validé, quand on appelle l'envoi, alors l'API répond 409 et aucun mail n'est envoyé.

### US-05 · Suivre mes candidatures (à faire)
En tant que candidat, je veux voir où en sont mes candidatures, afin de savoir qui relancer.
- C1 · Étant donné trois candidatures de Camille, quand elle ouvre son suivi, alors elle les voit avec leur offre et leur statut, la plus récente en premier.
- C2 · Étant donné un filtre « envoyée », quand elle l'applique, alors seules les candidatures envoyées s'affichent.
- C3 · Étant donné aucune candidature, quand elle ouvre son suivi, alors elle voit « Aucune candidature pour l'instant ».

### US-12 · Noter une réponse reçue (à faire)
En tant que candidat, je veux noter la réponse d'un employeur, afin de garder mon suivi à jour.
- C1 · Étant donné une candidature envoyée, quand Camille note une réponse avec un commentaire, alors la candidature passe au statut « réponse reçue », avec la date et le commentaire.
- C2 · Étant donné une candidature qui n'a pas été envoyée, quand on tente de noter une réponse, alors l'API répond 409.

## Données personnelles

### US-06 · Exporter et supprimer mes données (à faire)
En tant que candidat, je veux récupérer ou effacer toutes mes données, afin d'exercer mes droits sur mes données personnelles.
- C1 · Étant donné Camille, quand elle demande l'export, alors elle reçoit un fichier JSON avec son profil et ses candidatures, et aucune donnée d'un autre candidat.
- C2 · Étant donné Camille, quand elle confirme la suppression, alors son profil, ses brouillons et ses candidatures sont supprimés, ainsi que son compte Keycloak.
- C3 · Étant donné un compte supprimé, quand une requête arrive avec son ancien jeton, alors l'API ne renvoie plus aucune de ses données.

## Stories techniques à tout moment

### T-04 · CI GitHub Actions (à faire)
- C1 · Étant donné un push, quand la CI tourne, alors les tests de l'API (pytest), le style (Ruff) et les tests du front (npm test) passent ou le check est rouge.

### T-05 · Monitoring (fait · C4 côté nginx à vérifier au premier lancement de production)
- C1 · Étant donné l'API lancée, quand Prometheus la consulte, alors ses métriques (requêtes, durées, erreurs) sont collectées.
- C2 · Étant donné Grafana démarré, quand on l'ouvre, alors un tableau de bord de l'API est déjà là, sans configuration manuelle.
- C3 · Les métriques ne contiennent aucune donnée personnelle (identifiant, métier, compétences), et une adresse inconnue ne crée pas de nouvelle série : un visiteur ne peut pas faire grossir Prometheus en appelant des adresses au hasard.
- C4 · En production, /api/metrics n'est pas joignable depuis l'extérieur (nginx répond 404) : seul Prometheus lit les métriques, par le réseau monitoring. La route /metrics n'apparaît pas dans l'OpenAPI.

### T-06 · Client Angular généré depuis l'OpenAPI (à faire)
- C1 · Étant donné une route ajoutée à l'API, quand on régénère le client, alors le front dispose de la méthode correspondante, typée, sans code écrit à la main.

### T-07 · Sécurité automatisée (à faire)
Des outils gratuits, lancés en conteneur et dans la CI, trouvent ce que les tests écrits ne couvrent pas. Les règles de sécurité propres à Postula restent des critères des stories (US-01 C3 et C4, US-08 C3 et C5 à C7, US-10 C2, US-11 C3, US-06).
- C1 · Étant donné le code de l'API, quand Ruff tourne avec les règles S (flake8-bandit), alors il ne signale rien. Seule exception : S101 (assert) dans tests/.
- C2 · Étant donné les dépendances, quand uv audit (API) et npm audit (front) tournent, alors aucune vulnérabilité connue n'est laissée sans traitement ; une exception acceptée est justifiée dans une décision.
- C3 · Étant donné tout l'historique du dépôt, quand gitleaks tourne, alors il ne trouve aucun secret.
- C4 · Le conteneur api ne tourne pas en root (ligne USER dans son Dockerfile). Étant donné les images api et web construites, quand Trivy les analyse, alors aucune vulnérabilité critique n'est trouvée, sinon la CI est rouge.
- C5 · Après US-08 : étant donné l'API lancée avec un jeton de test, quand le scan d'API de ZAP et Schemathesis tournent à partir de l'OpenAPI, alors aucune alerte haute n'est laissée sans traitement et aucune réponse 500 n'apparaît.
- Calendrier : C1 à C3 tout de suite ; C4 avec US-08 (USER) et T-04 (Trivy dans la CI) ; C5 après US-08.

## Options

### US-07 · Suggestions d'offres à partir de mon profil (RAG) (option)
En tant que candidat, je veux des offres suggérées à partir de mon profil complet, au-delà du seul métier visé. À cadrer après le cours sur l'intégration d'un LLM.

### US-13 · App mobile : consulter mes candidatures (option · React Native, hors Docker)
- C1 · Étant donné Camille, quand elle se connecte dans l'app, alors Keycloak l'authentifie (client postula-mobile, PKCE).
- C2 · Étant donné Camille connectée, quand elle ouvre l'app, alors elle voit la même liste que dans US-05.
