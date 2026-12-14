"""Livello servizi per le statistiche."""
from sqlalchemy.orm import Session

from app.data import stats as stats_data


def tickets_per_customer(session: Session) -> list[tuple]:
    return stats_data.tickets_per_customer(session)
