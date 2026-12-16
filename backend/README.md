# SmartBoard Backend

Spring Boot 3 modular monolith (Java 21, Maven). It is the system of record for SmartBoard, backed by PostgreSQL.

## Layout

```
src/main/java/com/smartboard/
  SmartBoardApplication.java   entry point
  shared/                      cross-cutting config, error handling, security wiring
  auth/ user/ property/ tenancy/ maintenance/ communication/ notification/
  mlclient/                    REST client for the ML service
src/main/resources/
  application.yml              config (all secrets come from environment variables)
  db/migration/                Flyway migrations: V<n>__description.sql
src/test/java/com/smartboard/  tests mirror the main package layout
```

Each domain package owns its own API, application logic, domain model and persistence. When a domain is implemented, organise it internally as `api/`, `application/`, `domain/`, `infrastructure/`. A domain must not reach into another domain's internals; call its public API or use events.

## Prerequisites

- JDK 21 (a newer JDK works because the build targets `release 21`, but CI and Docker use 21)
- Docker (PostgreSQL for local runs and Testcontainers for tests)

## Run locally

1. From the repo root: `cp .env.example .env` and set `DB_PASSWORD`.
2. Start the database: `docker compose up -d postgres`.
3. Export the variables and start the app:
   ```
   set -a; source ../.env; set +a
   ./mvnw spring-boot:run -Dspring-boot.run.profiles=dev
   ```
4. Health check: http://localhost:8080/actuator/health

## Test

```
./mvnw test
```

Integration tests start PostgreSQL via Testcontainers, so Docker must be running.

## Database migrations

Add SQL files to `src/main/resources/db/migration/` named `V<n>__description.sql`. Never edit a migration that has been merged; add a new one. Hibernate is set to `validate`, so the schema is only changed by migrations.

## Notes

- Spring Security is on the classpath, so every endpoint is locked until the auth domain defines the rules.
