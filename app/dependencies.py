"""Dependency dell'app (API07: Session per richiesta, impostazioni, log, risorsa 404)."""
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.database import Settings, engine, get_settings
from app.models import Ticket
from app.services import tickets as tickets_service

SettingsDep = Annotated[Settings, Depends(get_settings)]


def get_session() -> Iterator[Session]:
    """Una Session per richiesta: la usano route, servizi e dati, e si chiude a richiesta finita."""
    with Session(engine, expire_on_commit=False) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def log_request(request: Request) -> None:
    """Dependency globale sull'app: stampa metodo e percorso di ogni richiesta."""
    print(f"[request] {request.method} {request.url.path}")


def get_ticket_or_404(ticket_id: int, session: SessionDep) -> Ticket:
    """Restituisce il ticket nella Session corrente (usabile anche in PUT/PATCH/DELETE) o 404."""
    return tickets_service.get_ticket(session, ticket_id)


TicketDep = Annotated[Ticket, Depends(get_ticket_or_404)]
