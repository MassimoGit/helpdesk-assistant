"""Routes dei ticket."""
from typing import Annotated

from fastapi import APIRouter, Query, status

from app.dependencies import SessionDep, TicketDep
from app.schemas import (
    TicketCreate,
    TicketDetail,
    TicketListRow,
    TicketPatch,
    TicketPriority,
    TicketRead,
    TicketStatus,
    TicketSummary,
    TicketUpdate,
)
from app.services import tickets as tickets_service

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.get("")
def list_tickets(
    session: SessionDep,
    status: TicketStatus | None = None,
    priority: TicketPriority | None = None,
    page: Annotated[int, Query(ge=1)] = 1,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[TicketSummary]:
    return tickets_service.list_tickets(session, status=status, priority=priority, page=page, limit=limit)


@router.get("/overview")
def list_overview(session: SessionDep) -> list[TicketListRow]:
    return tickets_service.list_overview(session)


@router.get("/{ticket_id}", responses={404: {"description": "Ticket not found"}})
def get_ticket(ticket: TicketDep) -> TicketRead:
    return ticket


@router.get("/{ticket_id}/detail", responses={404: {"description": "Ticket not found"}})
def get_ticket_detail(ticket_id: int, session: SessionDep) -> TicketDetail:
    return tickets_service.get_ticket_detail(session, ticket_id)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Invalid customer/category/technician or violated constraint"}},
)
def create_ticket(data: TicketCreate, session: SessionDep) -> TicketRead:
    return tickets_service.create_ticket(session, data)


@router.put(
    "/{ticket_id}",
    responses={
        404: {"description": "Ticket not found"},
        409: {"description": "Invalid customer/category/technician or violated constraint"},
    },
)
def update_ticket(ticket: TicketDep, data: TicketUpdate, session: SessionDep) -> TicketRead:
    return tickets_service.update_ticket(session, ticket, data)


@router.patch(
    "/{ticket_id}",
    responses={
        404: {"description": "Ticket not found"},
        409: {"description": "Invalid customer/category/technician or violated constraint"},
    },
)
def patch_ticket(ticket: TicketDep, data: TicketPatch, session: SessionDep) -> TicketRead:
    return tickets_service.patch_ticket(session, ticket, data)


@router.delete(
    "/{ticket_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        404: {"description": "Ticket not found"},
        409: {"description": "Invalid customer/category/technician or violated constraint"},
    },
)
def delete_ticket(ticket: TicketDep, session: SessionDep) -> None:
    tickets_service.delete_ticket(session, ticket)
