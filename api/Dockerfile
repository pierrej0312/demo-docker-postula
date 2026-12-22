# Partir d'une image Python officielle
FROM python:3.12-slim-trixie
# Ajouter l'outil uv, copié depuis son image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
WORKDIR /app
# Les dépendances d'abord : cette couche reste en cache tant qu'elles ne changent pas
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project
# Puis le code
COPY . .
RUN uv sync --locked
EXPOSE 8000
# Commande par défaut (prod) ; le dev la remplace dans compose.override.yaml
CMD ["uv", "run", "fastapi", "run", "app/main.py", "--port", "8000"]