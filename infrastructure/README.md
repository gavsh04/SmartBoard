# Infrastructure

Local development infrastructure. The Compose file is at the repository root, so `docker compose` works from there.

| Service | Default | Notes |
|---|---|---|
| `postgres` | localhost:5432 | PostgreSQL 16, data in the `postgres-data` volume |
| `ml-service` | localhost:8000 | built from `ml-service/` |
| `backend` | localhost:8080 | optional, `--profile backend` |

## Use

```
cp .env.example .env        # set POSTGRES_PASSWORD (and DB_PASSWORD to match)
docker compose up -d postgres ml-service
docker compose ps
docker compose down         # keep data
docker compose down -v      # also delete the database volume
```

`docker/postgres/` is for database init scripts, if ever needed. Schema changes belong in Flyway migrations in `backend/`, not here.

There is no production deployment configuration yet. It will be added once a hosting target is agreed.
