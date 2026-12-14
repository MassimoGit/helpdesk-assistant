"""Model ORM della tabella helpdesk_ai.ticket."""
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.categories import Category
    from app.models.customers import Customer
    from app.models.interventions import Intervention
    from app.models.technicians import Technician


class Ticket(Base):
    __tablename__ = "ticket"

    ticket_id: Mapped[int] = mapped_column("id_ticket", primary_key=True)
    customer_id: Mapped[int] = mapped_column("id_cliente", ForeignKey("clienti.id_cliente"))
    technician_id: Mapped[int | None] = mapped_column("id_tecnico", ForeignKey("tecnici.id_tecnico"))
    category_id: Mapped[int] = mapped_column("id_categoria", ForeignKey("categorie.id_categoria"))
    subject: Mapped[str] = mapped_column("oggetto")
    description: Mapped[str] = mapped_column("descrizione")
    priority: Mapped[str] = mapped_column("priorita")
    status: Mapped[str] = mapped_column("stato")
    opened_at: Mapped[datetime] = mapped_column("aperto_il", insert_default=func.now())
    closed_at: Mapped[datetime | None] = mapped_column("chiuso_il")
    amount: Mapped[Decimal] = mapped_column("importo")

    customer: Mapped["Customer"] = relationship(back_populates="tickets")
    technician: Mapped["Technician | None"] = relationship(back_populates="tickets")
    category: Mapped["Category"] = relationship(back_populates="tickets")
    interventions: Mapped[list["Intervention"]] = relationship(
        back_populates="ticket",
        order_by="Intervention.started_at",
        cascade="all, delete-orphan",
    )
