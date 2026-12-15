#!/bin/sh
# Runs once, when the data volume is first created. Creates the read-only role
# used by query code. Table grants are applied by db/schema.sql.
set -e
psql -v ON_ERROR_STOP=1 -v ropass="$FLOATCHAT_RO_PASSWORD" \
     --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'SQL'
CREATE ROLE floatchat_ro LOGIN PASSWORD :'ropass'
    NOSUPERUSER NOCREATEDB NOCREATEROLE;
ALTER ROLE floatchat_ro SET default_transaction_read_only = on;
GRANT CONNECT ON DATABASE floatchat TO floatchat_ro;
GRANT USAGE ON SCHEMA public TO floatchat_ro;
SQL
