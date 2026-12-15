"""Livello servizi per i clienti dell'helpdesk."""
from sqlalchemy.orm import Session

from app.data import customers as customers_data
from app.models import Customer


def list_customers(session: Session) -> list[Customer]:
    """Restituisce l'elenco dei clienti con i rispettivi ticket."""
    return customers_data.list_customers_with_tickets(session)
