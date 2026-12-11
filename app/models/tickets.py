"""Model ORM della tabella helpdesk_ai.ticket."""
from datetime import datetime
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Ticket(Base):
    __tablename__ = "ticket"

    ticket_id: Mapped[int] = mapped_column("id_ticket", primary_key=True)
    customer_id: Mapped[int] = mapped_column("id_cliente")
    technician_id: Mapped[int | None] = mapped_column("id_tecnico")
    category_id: Mapped[int] = mapped_column("id_categoria")
    subject: Mapped[str] = mapped_column("oggetto")
    description: Mapped[str] = mapped_column("descrizione")
    priority: Mapped[str] = mapped_column("priorita")
    status: Mapped[str] = mapped_column("stato")
    opened_at: Mapped[datetime] = mapped_column("aperto_il", insert_default=func.now())
    closed_at: Mapped[datetime | None] = mapped_column("chiuso_il")
    amount: Mapped[Decimal] = mapped_column("importo")
