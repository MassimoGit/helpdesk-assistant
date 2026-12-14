"""Schemi Pydantic per i ticket dell'helpdesk e le viste aggregate."""
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.categories import CategoryRead
from app.schemas.customers import CustomerRead
from app.schemas.interventions import InterventionRead
from app.schemas.technicians import TechnicianRead

TicketStatus = Literal["aperto", "in_lavorazione", "in_attesa_cliente", "risolto", "chiuso", "annullato"]
TicketPriority = Literal["bassa", "media", "alta", "critica"]


class TicketSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    ticket_id: int
    customer_id: int
    technician_id: int | None
    category_id: int
    subject: str
    priority: TicketPriority
    status: TicketStatus
    opened_at: datetime
    closed_at: datetime | None
    amount: Decimal


class TicketRead(TicketSummary):
    description: str


class TicketDetail(TicketRead):
    customer: CustomerRead
    category: CategoryRead
    technician: TechnicianRead | None
    interventions: list[InterventionRead]


class TicketListRow(BaseModel):
    ticket_id: int
    subject: str
    priority: TicketPriority
    status: TicketStatus
    customer_name: str
    category_name: str


class CustomerTicketStats(BaseModel):
    customer_id: int
    company_name: str
    tickets: int


class TicketCreate(BaseModel):
    customer_id: int
    category_id: int
    subject: str
    description: str
    technician_id: int | None = None
    priority: TicketPriority = "media"
    status: TicketStatus = "aperto"
    amount: Decimal = Field(default=Decimal("0.00"), ge=0)


class TicketUpdate(BaseModel):
    customer_id: int
    technician_id: int | None = None
    category_id: int
    subject: str
    description: str
    priority: TicketPriority
    status: TicketStatus
    closed_at: datetime | None = None
    amount: Decimal = Field(ge=0)


class TicketPatch(BaseModel):
    customer_id: int | None = None
    technician_id: int | None = None
    category_id: int | None = None
    subject: str | None = None
    description: str | None = None
    priority: TicketPriority | None = None
    status: TicketStatus | None = None
    closed_at: datetime | None = None
    amount: Decimal | None = Field(default=None, ge=0)
