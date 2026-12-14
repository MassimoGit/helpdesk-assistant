"""Model ORM della tabella helpdesk_ai.clienti."""
from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.tickets import Ticket


class Customer(Base):
    __tablename__ = "clienti"

    customer_id: Mapped[int] = mapped_column("id_cliente", primary_key=True)
    company_name: Mapped[str] = mapped_column("ragione_sociale")
    city: Mapped[str] = mapped_column("citta")
    sector: Mapped[str] = mapped_column("settore")
    email: Mapped[str | None] = mapped_column("email")
    phone: Mapped[str | None] = mapped_column("telefono")
    registered_at: Mapped[date] = mapped_column("data_registrazione")
    plan: Mapped[str] = mapped_column("piano")

    tickets: Mapped[list["Ticket"]] = relationship(back_populates="customer", order_by="Ticket.ticket_id")
