from fastapi import FastAPI

from app.api.routes import health

app = FastAPI(title="SmartBoard ML Service")
app.include_router(health.router)
