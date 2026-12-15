"""Livello dati dei ticket: riceve la Session della richiesta, usa flush e non fa commit."""
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload, selectinload

from app.errors import HelpdeskError, InterventionConflictError, TicketConflictError
from app.models import Intervention, Technician, Ticket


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


def get_ticket_detail(session: Session, ticket_id: int) -> Ticket | None:
    """Restituisce il ticket con cliente, categoria, tecnico e interventi precaricati."""
    query = (
        select(Ticket)
        .where(Ticket.ticket_id == ticket_id)
        .options(
            joinedload(Ticket.customer),
            joinedload(Ticket.category),
            joinedload(Ticket.technician),
            selectinload(Ticket.interventions).joinedload(Intervention.technician),
        )
    )
    return session.scalars(query).one_or_none()


def get_technician(session: Session, technician_id: int) -> Technician | None:
    """Restituisce il tecnico per ID, oppure None se non esiste."""
    return session.get(Technician, technician_id)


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


def add_intervention(session: Session, ticket: Ticket, values: dict) -> Intervention:
    """Crea un intervento collegandolo al ticket via relationship e precarica il tecnico."""
    intervention = Intervention(**values)
    ticket.interventions.append(intervention)
    _flush(session, conflict=InterventionConflictError())
    query = (
        select(Intervention)
        .where(Intervention.intervention_id == intervention.intervention_id)
        .options(joinedload(Intervention.technician))
        .execution_options(populate_existing=True)
    )
    return session.scalars(query).one()


def assign_technician(session: Session, ticket: Ticket, technician: Technician | None) -> Ticket:
    """Assegna o rimuove il tecnico sul ticket tramite la relationship."""
    ticket.technician = technician
    _flush(session)
    return ticket


def delete_ticket(session: Session, ticket: Ticket) -> None:
    """Segna il ticket per la cancellazione nella Session corrente."""
    session.delete(ticket)
    _flush(session)


def _flush(session: Session, conflict: HelpdeskError | None = None) -> None:
    try:
        session.flush()
    except IntegrityError:
        raise conflict or TicketConflictError()
