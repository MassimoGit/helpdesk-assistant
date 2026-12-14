"""Livello dati delle statistiche aggregate su più tabelle."""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Customer, Ticket


def tickets_per_customer(session: Session) -> list[tuple]:
    """Conteggio dei ticket per ogni cliente, inclusi eventuali clienti con zero ticket."""
    query = (
        select(
            Customer.customer_id,
            Customer.company_name,
            func.count(Ticket.ticket_id).label("tickets"),
        )
        .join(Ticket, isouter=True)
        .group_by(Customer.customer_id, Customer.company_name)
        .order_by(func.count(Ticket.ticket_id).desc(), Customer.company_name)
    )
    return list(session.execute(query).all())
