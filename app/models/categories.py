"""Model ORM della tabella helpdesk_ai.categorie."""
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.tickets import Ticket


class Category(Base):
    __tablename__ = "categorie"

    category_id: Mapped[int] = mapped_column("id_categoria", primary_key=True)
    name: Mapped[str] = mapped_column("nome_categoria")
    parent_category_id: Mapped[int | None] = mapped_column("id_categoria_padre", ForeignKey("categorie.id_categoria"))

    tickets: Mapped[list["Ticket"]] = relationship(back_populates="category", order_by="Ticket.ticket_id")

    # Self-join ORM: la FK id_categoria_padre punta alla stessa tabella categorie.
    # remote_side=[category_id] indica a SQLAlchemy qual è il lato "padre" (1) della relazione.
    parent: Mapped["Category | None"] = relationship(
        remote_side=[category_id],
        back_populates="children",
    )
    children: Mapped[list["Category"]] = relationship(
        back_populates="parent",
        order_by="Category.category_id",
    )
