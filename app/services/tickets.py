"""Livello servizi: regole di dominio sui ticket, indipendente da HTTP."""
from app.data import tickets as tickets_data
from app.errors import TicketNotFoundError
from app.models import Ticket
from app.schemas import TicketCreate, TicketPatch, TicketPriority, TicketStatus, TicketUpdate


def list_tickets(
    status: TicketStatus | None = None,
    priority: TicketPriority | None = None,
    page: int = 1,
    limit: int = 20,
) -> list[Ticket]:
    offset = (page - 1) * limit
    return tickets_data.list_tickets(status=status, priority=priority, offset=offset, limit=limit)


def get_ticket(ticket_id: int) -> Ticket:
    """Restituisce il ticket richiesto o solleva TicketNotFoundError."""
    ticket = tickets_data.get_ticket(ticket_id)
    if ticket is None:
        raise TicketNotFoundError(ticket_id)
    return ticket


def create_ticket(data: TicketCreate) -> Ticket:
    return tickets_data.create_ticket(data.model_dump())


def update_ticket(ticket_id: int, data: TicketUpdate) -> Ticket:
    ticket = tickets_data.update_ticket(ticket_id, data.model_dump())
    if ticket is None:
        raise TicketNotFoundError(ticket_id)
    return ticket


def patch_ticket(ticket_id: int, data: TicketPatch) -> Ticket:
    ticket = tickets_data.update_ticket(ticket_id, data.model_dump(exclude_unset=True))
    if ticket is None:
        raise TicketNotFoundError(ticket_id)
    return ticket


def delete_ticket(ticket_id: int) -> None:
    if not tickets_data.delete_ticket(ticket_id):
        raise TicketNotFoundError(ticket_id)
