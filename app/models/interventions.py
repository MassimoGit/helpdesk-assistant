"""Model ORM della tabella helpdesk_ai.interventi."""
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.technicians import Technician
    from app.models.tickets import Ticket


class Intervention(Base):
    __tablename__ = "interventi"

    intervention_id: Mapped[int] = mapped_column("id_intervento", primary_key=True)
    ticket_id: Mapped[int] = mapped_column("id_ticket", ForeignKey("ticket.id_ticket"))
    technician_id: Mapped[int] = mapped_column("id_tecnico", ForeignKey("tecnici.id_tecnico"))
    started_at: Mapped[datetime] = mapped_column("iniziato_il")
    minutes: Mapped[int] = mapped_column("minuti")
    note: Mapped[str | None] = mapped_column("nota")

    ticket: Mapped["Ticket"] = relationship(back_populates="interventions")
    technician: Mapped["Technician"] = relationship()
