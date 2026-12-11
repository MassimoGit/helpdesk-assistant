"""Livello dati dei ticket: ogni funzione apre e chiude la propria Session."""
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import engine
from app.errors import TicketConflictError
from app.models import Ticket


def list_tickets(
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
    with Session(engine) as session:
        return list(session.scalars(query).all())


def get_ticket(ticket_id: int) -> Ticket | None:
    """Restituisce il ticket per ID, oppure None se non esiste."""
    with Session(engine) as session:
        return session.get(Ticket, ticket_id)


def create_ticket(values: dict) -> Ticket:
    ticket = Ticket(**values)
    with Session(engine) as session:
        session.add(ticket)
        _commit(session)
        session.refresh(ticket)
        return ticket


def update_ticket(ticket_id: int, changes: dict) -> Ticket | None:
    """Applica i campi passati in changes (usato sia da PUT sia da PATCH)."""
    with Session(engine) as session:
        ticket = session.get(Ticket, ticket_id)
        if ticket is None:
            return None
        for field, value in changes.items():
            setattr(ticket, field, value)
        _commit(session)
        session.refresh(ticket)
        return ticket


def delete_ticket(ticket_id: int) -> bool:
    """Cancella il ticket per ID; restituisce False se non esiste."""
    with Session(engine) as session:
        ticket = session.get(Ticket, ticket_id)
        if ticket is None:
            return False
        session.delete(ticket)
        session.commit()
        return True


def _commit(session: Session) -> None:
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise TicketConflictError()
