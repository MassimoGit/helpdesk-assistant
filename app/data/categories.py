"""Livello dati delle categorie: esempio di self-join ORM con relationship autoreferenziale."""
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models import Category


def list_categories_with_hierarchy(session: Session) -> list[Category]:
    """Restituisce tutte le categorie con padre (LEFT OUTER JOIN via joinedload) e sottocategorie."""
    # joinedload(Category.parent) genera automaticamente la self-join:
    # LEFT OUTER JOIN helpdesk_ai.categorie AS categorie_1 ON ...
    query = (
        select(Category)
        .options(
            joinedload(Category.parent),
            selectinload(Category.children),
        )
        .order_by(Category.category_id)
    )
    return list(session.scalars(query).all())
