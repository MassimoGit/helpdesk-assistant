"""Livello servizi per le categorie (esempio di riferimento self-join)."""
from sqlalchemy.orm import Session

from app.data import categories as categories_data
from app.models import Category


def list_categories(session: Session) -> list[Category]:
    """Restituisce le categorie con padre e figlie precaricati."""
    return categories_data.list_categories_with_hierarchy(session)
