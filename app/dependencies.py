"""Dependency condivise dell'app (API06: impostazioni, log richieste, risorsa 404 in GET)."""
from typing import Annotated

from fastapi import Depends, Request

from app.database import Settings, get_settings
from app.models import Ticket
from app.services import tickets as tickets_service

SettingsDep = Annotated[Settings, Depends(get_settings)]


def log_request(request: Request) -> None:
    """Dependency globale sull'app: stampa metodo e percorso di ogni richiesta."""
    print(f"[request] {request.method} {request.url.path}")


def get_ticket_or_404(ticket_id: int) -> Ticket:
    """Restituisce il ticket dal DB (oggetto detached, adatto solo a GET) o solleva 404."""
    return tickets_service.get_ticket(ticket_id)


TicketDep = Annotated[Ticket, Depends(get_ticket_or_404)]
