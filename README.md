# FMME-Software
Face Macro and Micro Emotion Software

```bash
 cd /workspaces/FMME-Software/project && . /workspaces/FMME-Software/.venv/bin/activate && python -m pytest
```

## Cloud Postgres Access

1. Copy `.env.example` to `.env` and set your real Postgres connection in `DATABASE_URL`.
2. Run the connectivity check:

```bash
cd /workspaces/FMME-Software
. /workspaces/FMME-Software/.venv/bin/activate
python -m project.src.core.cloud_db_access
```

This executes `SELECT VERSION()` using `psycopg2` and prints the server version.

## Cloud Kafka Access

1. Fill Kafka values in `.env` (see `.env.example`):
	- `KAFKA_BOOTSTRAP_SERVERS`
	- `KAFKA_USERNAME`
	- `KAFKA_PASSWORD`
	- `KAFKA_TOPIC`
	- `KAFKA_SSL_CA_FILE`
2. Ensure the CA certificate file exists at `project/certs/aiven-ca.pem`.
3. Run the Kafka connectivity and produce test:

```bash
cd /workspaces/FMME-Software
. /workspaces/FMME-Software/.venv/bin/activate
python -m project.src.core.kafka_access
```

The script connects to Kafka over SSL/SASL and publishes one `healthcheck` event to `KAFKA_TOPIC`.

## Production Database Setup

- SQLite is removed from runtime defaults.
- Set a PostgreSQL `DATABASE_URL` in `.env`.
- Apply migrations before starting the API:

```bash
cd /workspaces/FMME-Software/project
. /workspaces/FMME-Software/.venv/bin/activate
alembic upgrade head
```
