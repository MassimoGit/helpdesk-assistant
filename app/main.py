"""Punto di ingresso dell'applicazione FastAPI."""
from fastapi import Depends, FastAPI

from app.database import settings
from app.dependencies import SettingsDep, log_request
from app.errors import register_error_handlers
from app.routers import categories, customers, tickets

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    dependencies=[Depends(log_request)],
)
register_error_handlers(app)
app.include_router(tickets.router)
app.include_router(customers.router)
app.include_router(categories.router)


@app.get("/")
def root(settings: SettingsDep) -> dict[str, str]:
    return {"app": settings.app_name, "version": settings.app_version}
