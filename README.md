<div align="center">

# Postula

**Préparer et suivre ses candidatures, avec une IA qui rédige et un candidat qui décide.**

Une application complète qui tourne entièrement dans Docker.
Ce README sert aussi de visite guidée : il explique Docker à partir des fichiers du projet.

![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![Angular](https://img.shields.io/badge/Front-Angular%20Material-DD0031?logo=angular&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17%20%2B%20pgvector-4169E1?logo=postgresql&logoColor=white)
![Keycloak](https://img.shields.io/badge/Auth-Keycloak-4D4D4D?logo=keycloak&logoColor=white)
![n8n](https://img.shields.io/badge/Automatisations-n8n-EA4B71?logo=n8n&logoColor=white)
![Ollama](https://img.shields.io/badge/IA%20locale-Ollama-000000?logo=ollama&logoColor=white)

[Le projet](#le-projet) · [Démarrer](#démarrer) · [Comprendre Docker](#comprendre-docker-avec-ce-projet) · [Dépannage](#dépannage) · [Travailler avec l'IA](#travailler-avec-lia)

</div>

---

## Le projet

Un chercheur d'emploi tient son profil, consulte des offres et prépare ses candidatures. L'IA locale propose un brouillon de lettre, **rien ne part sans la validation du candidat**, et une offre ne reçoit jamais deux fois la même candidature.

Pour faire ça, il faut plusieurs programmes qui travaillent ensemble :

| Pièce | Ce qu'elle fait dans Postula |
|---|---|
| **PostgreSQL** | Garde les profils, les offres, les candidatures |
| **API FastAPI** | Les règles métier : qui peut voir quoi, quand une candidature peut partir |
| **Front Angular** | Les écrans du candidat |
| **Keycloak** | Les comptes et la connexion, partagés par le front et l'API |
| **Ollama** | L'IA locale qui rédige les brouillons de lettre |
| **n8n** | Les automatisations : envoyer la candidature validée, relancer |
| **Mailpit** | Un faux serveur de mail : en dev, tous les mails arrivent ici, nulle part ailleurs |

Installer et configurer tout ça à la main sur chaque poste prendrait une journée, avec des versions différentes chez chacun. Avec Docker, **une commande** lance tout, à l'identique pour tout le monde. Les sections ci-dessous expliquent comment.

> [!NOTE]
> Toutes les données du dépôt sont fictives. Le périmètre complet est dans [docs/projet.md](docs/projet.md), les stories dans [docs/backlog.md](docs/backlog.md).

## Démarrer

**Prérequis :** Docker Desktop (avec WSL 2 sous Windows), Git, VS Code.

```powershell
git clone <adresse du dépôt>
cd postula
Copy-Item .env.example .env   # puis remplacer les valeurs « a-remplacer »
docker compose up -d
docker compose ps -a
```

**Attendu :** `db-setup` et `ollama-model-init` en « Exited (0) », tous les autres en « Up ». Le premier lancement télécharge les images et le modèle d'IA : comptez plusieurs minutes.

| Service | Adresse en dev |
|---|---|
| Keycloak (console d'administration) | http://localhost:8080 |
| Mailpit (les mails envoyés) | http://localhost:8025 |
| n8n | http://localhost:5678 |
| Ollama (API, sans interface) | http://localhost:11435 |
| API et sa documentation | http://localhost:8000/docs |
| Front | http://localhost:4200 |
| Prometheus (cibles : menu Status) | http://localhost:9090 |
| Grafana (dossier Postula, compte dans votre `.env`) | http://localhost:3000 |

Comptes de démo Keycloak : `camille.martin@postula.local` (candidat) et `admin@postula.local` (administrateur), mots de passe dans votre `.env`.

---

## Comprendre Docker avec ce projet

Dix étapes, dans l'ordre. Chacune renvoie vers le fichier concerné, montre l'extrait utile et propose une commande pour vérifier par vous-même.

```mermaid
flowchart LR
    e1["1 Image<br/>et conteneur"] --> e2["2 Le fichier<br/>compose"] --> e3["3 Les variables<br/>et le .env"]
    e3 --> e4["4 Les volumes"] --> e5["5 Les réseaux<br/>et les ports"] --> e6["6 Healthcheck<br/>et ordre"]
    e6 --> e7["7 Les profils"] --> e8["8 Dev et prod"] --> e9["9 Le Dockerfile"]
    e9 --> e10["10 Le dev container"]
```

### 1 · Image et conteneur

- **Une image** est un modèle figé : un système minimal plus un programme et tout ce dont il a besoin (PostgreSQL, Keycloak, Ollama...). On la télécharge ou on la construit une fois.
- **Un conteneur** est une image en train de tourner : un processus isolé, avec ses propres fichiers. On peut en lancer plusieurs à partir de la même image, et en supprimer un sans toucher à l'image.

Une image, c'est la recette ; un conteneur, c'est le plat servi. On jette le plat, on garde la recette.

**Dans le projet :** les services `db` et `db-setup` utilisent **la même image** (`pgvector/pgvector:pg17`). Le premier lance le serveur PostgreSQL ; le second lance une autre commande (`psql`) avec la même image, puis s'arrête. Une image ne fait pas une seule chose : elle fournit des programmes, la commande choisit lequel tourne.

> **Essayez :** `docker image ls` liste les images téléchargées. `docker compose ps -a` liste les conteneurs du projet. Après un `docker compose down`, les conteneurs ont disparu, les images sont toujours là.

### 2 · Le fichier compose

[compose.yaml](compose.yaml) décrit **tous les conteneurs du projet** et leurs liens. Chaque bloc sous `services:` devient un conteneur. Voici le service de la base, ligne par ligne :

```yaml
services:
  db:                                   # le nom du service, et son adresse sur le réseau
    image: pgvector/pgvector:pg17       # l'image à utiliser (PostgreSQL 17 + l'extension pgvector)
    environment:                        # les variables passées au conteneur
      POSTGRES_USER: ${POSTGRES_USER:?copiez .env.example en .env}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?copiez .env.example en .env}
      POSTGRES_DB: ${POSTGRES_DB:-postgres}
    volumes:
      - db-data:/var/lib/postgresql/data   # les données survivent au conteneur (étape 4)
    healthcheck:                           # comment savoir que la base est prête (étape 6)
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
    networks:
      - backend                            # le réseau sur lequel il est joignable (étape 5)
```

Le reste du fichier suit le même modèle. En bas, `networks:` et `volumes:` déclarent les réseaux et les volumes utilisés par les services.

> **Essayez :** `docker compose config` affiche le fichier tel que Docker le comprend, avec les variables remplacées. C'est la première commande à lancer quand quelque chose ne marche pas.

### 3 · Les variables et le fichier .env

Les mots de passe ne sont jamais écrits dans [compose.yaml](compose.yaml) : il contient des **références** comme `${POSTGRES_PASSWORD}`, que Docker remplace par les valeurs du fichier `.env`.

| Écriture | Signification |
|---|---|
| `${POSTGRES_DB:-postgres}` | La valeur du `.env`, ou `postgres` si elle manque |
| `${POSTGRES_PASSWORD:?copiez .env.example en .env}` | La valeur du `.env` ; si elle manque, Docker s'arrête avec ce message |
| `$${POSTGRES_USER}` | Le double `$` dit à Docker de ne **pas** remplacer : c'est le conteneur qui lira sa propre variable |

- [.env.example](.env.example) est commité : il donne la liste des variables, avec des valeurs factices.
- `.env` contient vos vraies valeurs : il est dans [.gitignore](.gitignore), il ne part jamais sur Git.

> **Essayez :** renommez provisoirement votre `.env`, puis lancez `docker compose config`. Docker refuse et affiche « copiez .env.example en .env ». Remettez le fichier.

### 4 · Les volumes

Un conteneur est jetable : tout ce qu'il écrit disparaît avec lui. Pour garder des données, on les range **hors du conteneur**, dans un volume. Le projet utilise deux sortes de volumes :

| Sorte | Exemple dans le projet | À quoi ça sert |
|---|---|---|
| **Volume nommé**, géré par Docker | `db-data:/var/lib/postgresql/data` | Garder les données de la base, les modèles d'Ollama (`ollama-data`), les données de n8n (`n8n-data`) |
| **Dossier du projet monté** (bind mount) | `./db/setup:/setup:ro` | Donner au conteneur des fichiers du dépôt : le script SQL, le realm Keycloak. `:ro` = lecture seule |

- `docker compose down` supprime les conteneurs, **les volumes restent** : la base est intacte au prochain `up`.
- `docker compose down -v` supprime aussi les volumes : base vidée, modèle d'IA à retélécharger.

> **Essayez :** `docker volume ls` liste les volumes. Faites `docker compose down` puis `docker compose up -d` : vos comptes Keycloak et vos workflows n8n sont toujours là.

### 5 · Les réseaux et les ports

Compose relie les conteneurs par des **réseaux**. Sur un même réseau, un conteneur en joint un autre **par le nom de son service** :

- Keycloak se connecte à la base par `db:5432` (voir `KC_DB_URL_HOST: db` dans [compose.yaml](compose.yaml)).
- `ollama-model-init` parle à Ollama par `http://ollama:11434`.
- Keycloak envoie ses mails à `mailpit:1025`.

Dans un conteneur, `localhost` désigne **le conteneur lui-même**, pas votre PC. C'est l'erreur la plus fréquente.

Le projet déclare trois réseaux : `backend` (base, Keycloak, n8n, Ollama, Mailpit, API), `frontend` (front et API) et `monitoring` (Prometheus, Grafana et API). Le front ne sera jamais sur `backend` : il ne pourra pas joindre la base, même par erreur.

**Les ports** ouvrent un conteneur vers votre PC. Ils sont dans [compose.override.yaml](compose.override.yaml) :

```yaml
    ports:
      - "127.0.0.1:${KEYCLOAK_PORT:-8080}:8080"
      #  adresse du PC : port du PC     : port dans le conteneur
```

`127.0.0.1` limite l'accès à votre PC : les autres machines du réseau de la salle ne peuvent pas s'y connecter. La base n'a **aucun port publié** : seuls les conteneurs du réseau `backend` la voient.

```mermaid
flowchart LR
    pc(["Votre PC<br/>navigateur"])
    subgraph backend["réseau backend"]
        db[("db<br/>aucun port publié")]
        kc["keycloak<br/>8080"]
        n8n["n8n<br/>5678"]
        ollama["ollama<br/>11434"]
        mail["mailpit<br/>1025 et 8025"]
    end
    pc -- "localhost:8080" --> kc
    pc -- "localhost:5678" --> n8n
    pc -- "localhost:11435" --> ollama
    pc -- "localhost:8025" --> mail
    kc -- "db:5432" --> db
    n8n -- "db:5432" --> db
    kc -- "mailpit:1025" --> mail
```

> **Essayez :** `docker compose exec db getent hosts keycloak` affiche l'adresse IP que le réseau Docker donne au service `keycloak` : le nom suffit, personne n'a écrit cette IP nulle part. Depuis votre PC, `curl.exe http://localhost:11435/api/tags` interroge Ollama par le port publié (11435, parce que 11434 est souvent déjà pris par un Ollama installé sur le poste).

### 6 · Healthcheck et ordre de démarrage

« Le conteneur est lancé » ne veut pas dire « le programme est prêt » : PostgreSQL met quelques secondes à accepter des connexions. Le **healthcheck** pose régulièrement la question au conteneur :

```yaml
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 10s       # toutes les 10 secondes
      timeout: 5s         # la réponse doit arriver en 5 secondes
      retries: 5          # 5 échecs de suite = « unhealthy »
      start_period: 30s   # les échecs des 30 premières secondes ne comptent pas
```

Les autres services **attendent** grâce à `depends_on` :

| Condition | Signification | Dans le projet |
|---|---|---|
| `service_healthy` | Attendre que le service soit « healthy » | `db-setup` attend `db` ; `ollama-model-init` attend `ollama` |
| `service_completed_successfully` | Attendre qu'un conteneur jetable ait **fini sans erreur** | Keycloak et n8n attendent `db-setup` |

```mermaid
flowchart LR
    db["db<br/>healthy"] --> setup["db-setup<br/>terminé (0)"]
    setup --> kc["keycloak"]
    setup --> n8n["n8n"]
    mail["mailpit<br/>healthy"] --> kc
    ollama["ollama<br/>healthy"] --> init["ollama-model-init<br/>terminé (0)"]
```

**Les conteneurs jetables :** `db-setup` et `ollama-model-init` font un travail puis s'arrêtent (`restart: "no"`). « Exited (0) » est donc leur état normal : 0 veut dire « terminé sans erreur ».

- `db-setup` lance [db/setup/01-bases.sql](db/setup/01-bases.sql) à **chaque** démarrage : il crée les comptes et les bases qui manquent et réaligne les mots de passe sur le `.env`. Pourquoi ? Les scripts d'initialisation de l'image PostgreSQL ne tournent que sur une base vide : un `.env` modifié ensuite cassait tout. Voir [la décision 0004](docs/decisions/0004-comptes-de-base-a-chaque-demarrage.md).
- `ollama-model-init` télécharge le modèle choisi dans `OLLAMA_MODEL`, une fois Ollama prêt.

> **Essayez :** `docker compose logs db-setup` montre ce que le script a fait (`CREATE ROLE`, `ALTER ROLE`, `CREATE DATABASE`). Relancez `docker compose up -d` : cette fois, plus de `CREATE`, seulement des `ALTER ROLE`. Le script peut tourner autant de fois qu'on veut.

### 7 · Les profils

Tout lancer n'est pas toujours utile, et Keycloak, n8n et Ollama ensemble pèsent lourd. Un service avec `profiles:` ne démarre **que si son profil est demandé** :

| Profil | Services | Dans quel fichier |
|---|---|---|
| (aucun) | db, db-setup, ollama, ollama-model-init | toujours lancés |
| `auth` | keycloak, mailpit | [compose.yaml](compose.yaml), [compose.override.yaml](compose.override.yaml) |
| `auto` | n8n, mailpit | idem |

Les profils lancés par défaut sont dans votre `.env` :

```
COMPOSE_PROFILES=auth,auto
```

> **Essayez :** retirez `auto` de `COMPOSE_PROFILES`, faites `docker compose up -d` : n8n ne démarre plus. Remettez-le.

### 8 · Un fichier pour le dev, un pour la prod

Le dev et la prod ne diffèrent pas seulement par des valeurs : en prod, pas de Mailpit, pas de comptes de démo, pas de port ouvert, et Keycloak tourne en mode production. Le projet découpe donc la configuration en trois fichiers :

| Fichier | Contenu | Quand il est lu |
|---|---|---|
| [compose.yaml](compose.yaml) | Le commun : services, réseaux, volumes | toujours |
| [compose.override.yaml](compose.override.yaml) | Le poste de dev : ports, Mailpit, comptes de démo, `start-dev` pour Keycloak | **automatiquement** avec `docker compose up` |
| [compose.prod.yaml](compose.prod.yaml) | Staging et prod : `start` pour Keycloak, adresses publiques, redémarrage automatique | seulement si on le demande |

Docker **fusionne** les fichiers : ce qui est dans l'override s'ajoute au commun ou le remplace. En prod :

```bash
docker compose --env-file .env.prod -f compose.yaml -f compose.prod.yaml up -d
```

Les valeurs de prod viennent de `.env.prod`, qui vit sur le serveur ; [.env.prod.example](.env.prod.example) en donne la liste.

> **Essayez :** `docker compose config` (fusion dev) puis `docker compose --env-file .env.prod.example -f compose.yaml -f compose.prod.yaml config` (fusion prod, avec les valeurs factices). Comparez le service keycloak dans les deux.

### 9 · Le Dockerfile de l'API

PostgreSQL, Keycloak ou Ollama arrivent en images **prêtes à l'emploi** : on les télécharge. L'API, elle, c'est notre code : il faut **construire** son image. C'est le rôle du **Dockerfile**, la recette de l'image. Voici [api/Dockerfile](api/Dockerfile) :

```dockerfile
# Partir d'une image Python officielle
FROM python:3.12-slim-trixie
# Ajouter l'outil uv, copié depuis son image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
# Se placer dans /app
WORKDIR /app
# Copier la liste des dépendances, puis les installer (pendant la construction)
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project
# Copier le code, puis installer le projet
COPY . .
RUN uv sync --locked
# La commande lancée au démarrage du conteneur
CMD ["uv", "run", "fastapi", "run", "app/main.py", "--port", "8000"]
```

Dans un Dockerfile, un commentaire occupe toute sa ligne : un `#` placé après une instruction ne serait pas un commentaire.

- **`RUN`** s'exécute **pendant la construction** de l'image ; **`CMD`** au **démarrage** du conteneur.
- Chaque instruction crée une couche. Docker réutilise les couches qui n'ont pas changé : on copie les dépendances **avant** le code, pour ne pas tout réinstaller à chaque modification d'une ligne.
- Dans le compose, `build:` remplace `image:` : `build: ./api` dit « construis l'image à partir du Dockerfile de ce dossier ».

### 10 · Le dev container : coder dans la boîte

Jusqu'ici, on mettait l'application dans la boîte. Avec un **dev container**, c'est le développeur qui y entre : la fenêtre de VS Code reste sur Windows, mais le terminal, Python, uv, Node, les extensions et les tests tournent dans un conteneur. Rien à installer sur le poste à part Docker Desktop, VS Code et l'extension Dev Containers.

| Fichier | Rôle |
|---|---|
| [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json) | Quels fichiers compose, quel service ouvrir (`dev`), quels services démarrer avec lui, quelles extensions, quelle commande après la création |
| [.devcontainer/compose.devcontainer.yaml](.devcontainer/compose.devcontainer.yaml) | Le service `dev` : le dépôt monté dans `/workspace`, l'environnement Python gardé dans le conteneur, les réseaux du projet |
| [.devcontainer/Dockerfile](.devcontainer/Dockerfile) | L'image de dev Python 3.12, plus uv copié depuis son image |

**Ouvrir :** Ctrl+Maj+P, puis « Dev Containers: Reopen in Container ». Le premier lancement est long (image, Node, extensions, `uv sync`) ; les suivants sont rapides.

| Où | Ce qu'on y fait |
|---|---|
| Terminal du dev container | `cd api && uv run pytest -q`, `uv run ruff check .`, `npm`, `ng`, Git |
| Terminal Windows | Les commandes `docker compose ...` : il n'y a pas de Docker dans le dev container |

Le dev container ne réserve aucun port : l'API (8000) et le front (4200) sont publiés par leurs services. Si vous lancez `ng serve` ou l'API dans le conteneur, arrêtez d'abord le service correspondant (`docker compose stop web`), sinon deux programmes se disputent le port.

> [!IMPORTANT]
> Une adresse dépend de l'endroit d'où l'on appelle. Depuis le dev container, Ollama est `http://ollama:11434` et la base `db:5432` (nom du service, port du conteneur). Depuis Windows, Ollama est `http://localhost:11435` (le port publié).

> **Essayez :** dans le terminal du dev container, `python -c "import socket; print(socket.gethostbyname('db'))"` affiche l'IP de la base, et `curl http://ollama:11434/api/tags` liste les modèles.

---

## Les autres pièces du projet

| Fichier | Ce qu'il fait |
|---|---|
| [db/setup/01-bases.sql](db/setup/01-bases.sql) | Crée les comptes et les bases (`postula`, `n8n`, `keycloak`), active pgvector. Les lignes qui commencent par `\` (`\getenv`, `\gexec`, `\connect`) sont des commandes de `psql`, pas du SQL : votre éditeur peut les souligner, le conteneur les comprend. |
| [keycloak/realms/dev/postula-realm.json](keycloak/realms/dev/postula-realm.json) | Le realm importé au démarrage : client `postula-web` avec PKCE, rôles, comptes de démo. Les `${...}` sont remplacés par les variables passées à Keycloak. Import uniquement si le realm n'existe pas encore. |
| [monitoring/prometheus/prometheus.yml](monitoring/prometheus/prometheus.yml) | Dit à Prometheus quoi lire : `api:8000/metrics`, toutes les 15 secondes. L'API est jointe par son nom de service, sur le réseau `monitoring`. |
| [monitoring/grafana/](monitoring/grafana/) | Le provisionnement de Grafana : la source de données Prometheus et le tableau de bord « Postula · API », chargés au démarrage, sans clic. Pour changer le tableau de bord, on modifie le JSON du dépôt, pas l'interface. |
| [.gitattributes](.gitattributes), [.editorconfig](.editorconfig) | Forcent les fins de ligne Linux (LF) : un script en fins de ligne Windows peut planter dans un conteneur. |

## Dépannage

Les erreurs rencontrées en construisant ce projet, et leur solution.

<details>
<summary><b>« password authentication failed for user "n8n" » (ou "keycloak")</b></summary>

Le compte existe avec un autre mot de passe, ou n'existe pas. Vérifiez que `db-setup` est en « Exited (0) » et lisez `docker compose logs db-setup`. Si `POSTGRES_PASSWORD` a changé après la création de la base, repartez d'une base neuve : `docker compose down`, `docker volume rm postula_db-data`, `docker compose up -d`.

</details>

<details>
<summary><b>db-setup en « Exited (1) »</b></summary>

`docker compose logs db-setup` donne l'erreur de `psql`. Causes vues : fichier absent de `db/setup/`, fins de ligne Windows, `APP_DB_USER` identique à `POSTGRES_USER`.

</details>

<details>
<summary><b>« port is already allocated » ou « ports are not available »</b></summary>

Un autre programme utilise déjà ce port sur votre PC. Pour savoir lequel, dans PowerShell : `Get-Process -Id (Get-NetTCPConnection -LocalPort 4200).OwningProcess`. Si c'est `Code`, VS Code relaie ce port vers un dev container : onglet Ports de VS Code, clic droit, « Stop Forwarding Port ». Si c'est `node`, un `ng serve` tourne encore. Sinon, changez le port côté PC dans `.env` (par exemple `WEB_PORT=4201`).

</details>

<details>
<summary><b>« Can't find stylesheet to import » ou « Cannot find module » dans le front</b></summary>

Une dépendance npm a été ajoutée (`npm install`, `ng add`), mais le conteneur `web` utilise encore l'ancien `node_modules`, gardé dans le volume anonyme `/app/node_modules`. Reconstruire en recréant ce volume : `docker compose up -d --build --renew-anon-volumes web`.

</details>

<details>
<summary><b>Un composant Material s'affiche sans aucun style</b></summary>

Le module du composant n'est pas importé. Pour `<button mat-flat-button>`, il faut `MatButtonModule` dans les `imports` du composant qui l'utilise. Sans import, Angular ne signale rien : `mat-flat-button` n'est plus qu'un attribut ignoré, et la remise à zéro de Tailwind retire même le style par défaut du navigateur.

</details>

<details>
<summary><b>Une classe Tailwind n'a aucun effet</b></summary>

Tailwind range ses classes dans une couche CSS (`@layer utilities`). Une règle hors couche l'emporte toujours sur une règle dans une couche : un style écrit dans un composant (par exemple `h1 { color: ... }`), ou les styles internes d'un composant Material, écrasent donc les classes Tailwind. Ouvrez http://localhost:4200/styles.css : si la classe y est, c'est un conflit de ce type. Retirez le style du composant ; pour l'apparence d'un composant Material, passez par le thème dans `src/styles.scss`. À l'inverse, la remise à zéro de Tailwind (Preflight) est elle aussi dans une couche : elle ne peut pas casser les composants Material.

</details>

<details>
<summary><b>« Found orphan containers (postula-dev-1) »</b></summary>

C'est le dev container : il est décrit dans `.devcontainer/`, pas dans `compose.yaml`, donc Compose le croit abandonné. Ne lancez surtout pas `--remove-orphans`. Pour faire taire l'avertissement : `COMPOSE_IGNORE_ORPHANS=true` dans `.env`.

</details>

<details>
<summary><b>Le realm postula n'apparaît pas dans Keycloak</b></summary>

Vérifiez que le fichier est bien dans `keycloak/realms/dev/`. Après une modification du JSON, supprimez le realm dans la console : l'import ne remplace pas un realm existant.

</details>

<details>
<summary><b>Keycloak ou n8n tournent encore après un docker compose down</b></summary>

`down` ne touche que les profils actifs. Avec `COMPOSE_PROFILES` dans le `.env`, c'est automatique ; sinon, ajoutez les mêmes `--profile` qu'au lancement.

</details>

---

## Travailler avec l'IA

Le dépôt dit à l'IA **quoi faire** (le backlog), **comment** (les instructions) et **où on en est** (la passation), en fichiers courts qu'elle n'ouvre que quand elle en a besoin.

```mermaid
flowchart LR
    story["Story<br/>docs/backlog.md"] --> tests["Tests écrits<br/>et commités"]
    tests --> code["L'IA code<br/>sans toucher aux tests"]
    code --> verif["Vérification<br/>tests + git diff"]
    verif --> relecture["Agents<br/>Relecteur, Sécurité"]
    relecture --> doc["Passation et backlog<br/>mis à jour"]
    doc --> commit(["Commit"])
```

| Fichier | Lu par | Rôle |
|---|---|---|
| [AGENTS.md](AGENTS.md) | Codex, Copilot | Sommaire et règles communes, joint à chaque demande |
| [api/AGENTS.md](api/AGENTS.md), [web/AGENTS.md](web/AGENTS.md) | Codex, Copilot | Règles de l'API et du front, lues dans leur dossier |
| [.continue/rules/](.continue/rules/) | Continue | Copies des trois fichiers ci-dessus |
| [.github/agents/](.github/agents/) | Copilot | Agents Relecteur, Testeur et Sécurité, en lecture seule |
| [docs/passation.md](docs/passation.md) | tous | Où en est le travail ; remplacé à chaque fin de tâche |

> [!TIP]
> Quota épuisé sur un outil ? Nouvelle conversation dans un autre : « lis AGENTS.md et docs/passation.md, puis continue ». Le contexte vit dans le dépôt, pas dans l'outil.

La méthode complète est dans [CONTRIBUTING.md](CONTRIBUTING.md).

## Documentation

| Document | Contenu |
|---|---|
| [docs/projet.md](docs/projet.md) | Le problème, les utilisateurs, le périmètre |
| [docs/glossaire.md](docs/glossaire.md) | Les mots du métier |
| [docs/backlog.md](docs/backlog.md) | Les stories et leurs critères Étant donné / Quand / Alors |
| [docs/architecture.md](docs/architecture.md) | Les services, les réseaux, les comptes, les données |
| [docs/decisions/](docs/decisions/) | Les choix techniques et leurs raisons |
| [docs/recherches/](docs/recherches/) | Les recherches, avec leurs sources |
| [docs/passation.md](docs/passation.md) | Où en est le travail |

## État du projet

- [x] Boîte Docker : base, comptes par service, Ollama et son modèle, Keycloak et son realm, Mailpit, n8n
- [x] Documentation et instructions de l'IA
- [x] API FastAPI : Dockerfile, service compose, route /sante en TDD
- [x] Dev container
- [x] US-01 : le profil candidat, en TDD (dépôt en mémoire ; la base arrive avec T-01)
- [x] Front Angular : Material, Tailwind, Dockerfile dev et prod, relais /api
- [ ] Workflows n8n et envoi des candidatures
- [x] Prometheus et Grafana : métriques de l'API et tableau de bord provisionné
- [ ] CI
