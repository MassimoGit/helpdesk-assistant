from app.schemas.categories import CategoryDetail, CategoryRead
from app.schemas.customers import CustomerRead
from app.schemas.interventions import InterventionCreate, InterventionRead
from app.schemas.technicians import TechnicianAssign, TechnicianRead
from app.schemas.tickets import (
    CustomerDetail,
    TicketCreate,
    TicketDetail,
    TicketPatch,
    TicketPriority,
    TicketRead,
    TicketStatus,
    TicketSummary,
    TicketUpdate,
)

__all__ = [
    "CategoryDetail",
    "CategoryRead",
    "CustomerDetail",
    "CustomerRead",
    "InterventionCreate",
    "InterventionRead",
    "TechnicianAssign",
    "TechnicianRead",
    "TicketCreate",
    "TicketDetail",
    "TicketPatch",
    "TicketPriority",
    "TicketRead",
    "TicketStatus",
    "TicketSummary",
    "TicketUpdate",
]
