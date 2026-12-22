\getenv app_db APP_DB_NAME
\getenv app_user APP_DB_USER
\getenv app_pwd APP_DB_PASSWORD
\getenv n8n_pwd N8N_DB_PASSWORD
\getenv kc_pwd KEYCLOAK_DB_PASSWORD

-- Comptes : créés s'ils manquent, mot de passe toujours réaligné sur le .env
SELECT format('CREATE ROLE %I LOGIN', :'app_user')
  WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = :'app_user') \gexec
ALTER ROLE :"app_user" WITH LOGIN PASSWORD :'app_pwd';

SELECT 'CREATE ROLE n8n LOGIN'
  WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'n8n') \gexec
ALTER ROLE n8n WITH LOGIN PASSWORD :'n8n_pwd';

SELECT 'CREATE ROLE keycloak LOGIN'
  WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'keycloak') \gexec
ALTER ROLE keycloak WITH LOGIN PASSWORD :'kc_pwd';

-- Bases : créées si elles manquent
SELECT format('CREATE DATABASE %I OWNER %I', :'app_db', :'app_user')
  WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = :'app_db') \gexec

SELECT 'CREATE DATABASE n8n OWNER n8n'
  WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'n8n') \gexec

SELECT 'CREATE DATABASE keycloak OWNER keycloak'
  WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'keycloak') \gexec

-- Extension vecteurs dans la base de l'application
\connect :"app_db"
CREATE EXTENSION IF NOT EXISTS vector;