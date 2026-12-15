"""Livello dati dei clienti: query ORM con relationship, senza join espliciti."""
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Customer


def list_customers_with_tickets(session: Session) -> list[Customer]:
    """Restituisce tutti i clienti con i propri ticket precaricati tramite selectinload."""
    query = (
        select(Customer)
        .options(selectinload(Customer.tickets))
        .order_by(Customer.customer_id)
    )
    return list(session.scalars(query).all())
