# SmartBoard ML Service

FastAPI + scikit-learn service. It is separate from the backend and is called only by the Spring Boot backend over REST. It does not access PostgreSQL.

## Layout

```
app/
  main.py          FastAPI app and router registration
  api/routes/      HTTP route modules
  schemas/         Pydantic request/response models
  services/        prediction and business logic
  models/          trained model artefacts and loading code
  core/            configuration
tests/             pytest
```

Only `GET /health` exists so far. Trained model files must not be committed unless the team agrees on a storage approach.

## Prerequisites

Python 3.12 (the Docker image uses 3.12).

## Run

```
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

## Test

```
pytest
```

## Docker

From the repo root: `docker compose up --build ml-service`.
