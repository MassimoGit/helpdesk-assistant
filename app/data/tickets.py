"""Livello dati dei ticket: riceve la Session della richiesta, usa flush e non fa commit."""
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.errors import TicketConflictError
from app.models import Ticket


def list_tickets(
    session: Session,
    status: str | None = None,
    priority: str | None = None,
    offset: int = 0,
    limit: int = 20,
) -> list[Ticket]:
    query = select(Ticket)
    if status is not None:
        query = query.where(Ticket.status == status)
    if priority is not None:
        query = query.where(Ticket.priority == priority)
    query = query.order_by(Ticket.ticket_id).offset(offset).limit(limit)
    return list(session.scalars(query).all())


def get_ticket(session: Session, ticket_id: int) -> Ticket | None:
    """Restituisce il ticket per ID, oppure None se non esiste."""
    return session.get(Ticket, ticket_id)


def create_ticket(session: Session, values: dict) -> Ticket:
    ticket = Ticket(**values)
    session.add(ticket)
    _flush(session)
    return ticket


def update_ticket(session: Session, ticket: Ticket, changes: dict) -> Ticket:
    """Applica i campi passati in changes sul ticket già caricato."""
    for field, value in changes.items():
        setattr(ticket, field, value)
    _flush(session)
    return ticket


def delete_ticket(session: Session, ticket: Ticket) -> None:
    """Segna il ticket per la cancellazione nella Session corrente."""
    session.delete(ticket)
    _flush(session)


def _flush(session: Session) -> None:
    try:
        session.flush()
    except IntegrityError:
        raise TicketConflictError()
