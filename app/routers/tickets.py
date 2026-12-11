"""Routes dei ticket."""
from typing import Annotated

from fastapi import APIRouter, Query, status

from app.dependencies import TicketDep
from app.schemas import TicketCreate, TicketPatch, TicketPriority, TicketRead, TicketStatus, TicketSummary, TicketUpdate
from app.services import tickets as tickets_service

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.get("")
def list_tickets(
    status: TicketStatus | None = None,
    priority: TicketPriority | None = None,
    page: Annotated[int, Query(ge=1)] = 1,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[TicketSummary]:
    return tickets_service.list_tickets(status=status, priority=priority, page=page, limit=limit)


@router.get("/{ticket_id}", responses={404: {"description": "Ticket not found"}})
def get_ticket(ticket: TicketDep) -> TicketRead:
    return ticket


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Invalid customer/category/technician or violated constraint"}},
)
def create_ticket(data: TicketCreate) -> TicketRead:
    return tickets_service.create_ticket(data)


@router.put(
    "/{ticket_id}",
    responses={
        404: {"description": "Ticket not found"},
        409: {"description": "Invalid customer/category/technician or violated constraint"},
    },
)
def update_ticket(ticket_id: int, data: TicketUpdate) -> TicketRead:
    return tickets_service.update_ticket(ticket_id, data)


@router.patch(
    "/{ticket_id}",
    responses={
        404: {"description": "Ticket not found"},
        409: {"description": "Invalid customer/category/technician or violated constraint"},
    },
)
def patch_ticket(ticket_id: int, data: TicketPatch) -> TicketRead:
    return tickets_service.patch_ticket(ticket_id, data)


@router.delete(
    "/{ticket_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Ticket not found"}},
)
def delete_ticket(ticket_id: int) -> None:
    tickets_service.delete_ticket(ticket_id)
