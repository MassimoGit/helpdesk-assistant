"""Model ORM della tabella helpdesk_ai.tecnici."""
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.tickets import Ticket


class Technician(Base):
    __tablename__ = "tecnici"

    technician_id: Mapped[int] = mapped_column("id_tecnico", primary_key=True)
    first_name: Mapped[str] = mapped_column("nome")
    last_name: Mapped[str] = mapped_column("cognome")
    email: Mapped[str] = mapped_column("email")
    phone: Mapped[str | None] = mapped_column("telefono")
    hired_at: Mapped[date] = mapped_column("data_assunzione")
    role: Mapped[str] = mapped_column("ruolo")
    salary: Mapped[Decimal] = mapped_column("stipendio")
    team_id: Mapped[int] = mapped_column("id_team")
    manager_id: Mapped[int | None] = mapped_column("id_responsabile")

    tickets: Mapped[list["Ticket"]] = relationship(back_populates="technician", order_by="Ticket.ticket_id")
