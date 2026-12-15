"""Livello servizi: regole di dominio sui ticket e commit delle modifiche."""
from sqlalchemy.orm import Session

from app.data import tickets as tickets_data
from app.errors import TechnicianNotFoundError, TicketNotFoundError
from app.models import Intervention, Ticket
from app.schemas import (
    InterventionCreate,
    TechnicianAssign,
    TicketCreate,
    TicketPatch,
    TicketPriority,
    TicketStatus,
    TicketUpdate,
)


def list_tickets(
    session: Session,
    status: TicketStatus | None = None,
    priority: TicketPriority | None = None,
    page: int = 1,
    limit: int = 20,
) -> list[Ticket]:
    offset = (page - 1) * limit
    return tickets_data.list_tickets(session, status=status, priority=priority, offset=offset, limit=limit)


def get_ticket(session: Session, ticket_id: int) -> Ticket:
    """Restituisce il ticket richiesto o solleva TicketNotFoundError."""
    ticket = tickets_data.get_ticket(session, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(ticket_id)
    return ticket


def get_ticket_detail(session: Session, ticket_id: int) -> Ticket:
    """Restituisce il dettaglio completo del ticket o solleva TicketNotFoundError."""
    ticket = tickets_data.get_ticket_detail(session, ticket_id)
    if ticket is None:
        raise TicketNotFoundError(ticket_id)
    return ticket


def create_ticket(session: Session, data: TicketCreate) -> Ticket:
    created = tickets_data.create_ticket(session, data.model_dump())
    session.commit()
    return created


def update_ticket(session: Session, ticket: Ticket, data: TicketUpdate) -> Ticket:
    updated = tickets_data.update_ticket(session, ticket, data.model_dump())
    session.commit()
    return updated


def patch_ticket(session: Session, ticket: Ticket, data: TicketPatch) -> Ticket:
    updated = tickets_data.update_ticket(session, ticket, data.model_dump(exclude_unset=True))
    session.commit()
    return updated


def add_intervention(session: Session, ticket: Ticket, data: InterventionCreate) -> Intervention:
    """Aggiunge un intervento al ticket via relationship e consolida la transazione."""
    created = tickets_data.add_intervention(session, ticket, data.model_dump())
    session.commit()
    return created


def assign_technician(session: Session, ticket: Ticket, data: TechnicianAssign) -> Ticket:
    """Assegna o rimuove il tecnico del ticket tramite relationship."""
    technician = None
    if data.technician_id is not None:
        technician = tickets_data.get_technician(session, data.technician_id)
        if technician is None:
            raise TechnicianNotFoundError(data.technician_id)
    tickets_data.assign_technician(session, ticket, technician)
    session.commit()
    return get_ticket_detail(session, ticket.ticket_id)


def delete_ticket(session: Session, ticket: Ticket) -> None:
    tickets_data.delete_ticket(session, ticket)
    session.commit()
