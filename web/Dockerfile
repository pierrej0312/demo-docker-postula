# Étape commune : les dépendances
FROM node:22-slim AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

# Dev : ng serve, le code est monté par le compose
FROM deps AS dev
EXPOSE 4200
CMD ["npx", "ng", "serve", "--host", "0.0.0.0", "--poll", "2000", "--proxy-config", "proxy.conf.json"]

# Construction de l'application
FROM deps AS build
COPY . .
RUN npx ng build --configuration production

# Prod : nginx sert les fichiers construits
FROM nginx:alpine AS prod
COPY --from=build /app/dist/postula-web/browser /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80