"""Eccezioni del dominio helpdesk e gestore HTTP collegato all'app."""
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


class HelpdeskError(Exception):
    """Base delle eccezioni sollevate dal livello servizi."""


class TicketNotFoundError(HelpdeskError):
    def __init__(self, ticket_id: int) -> None:
        self.ticket_id = ticket_id
        super().__init__(f"Ticket {ticket_id} not found")


class TechnicianNotFoundError(HelpdeskError):
    def __init__(self, technician_id: int) -> None:
        self.technician_id = technician_id
        super().__init__(f"Technician {technician_id} not found")


class TicketConflictError(HelpdeskError):
    def __init__(self, detail: str = "Invalid customer/category/technician or violated constraint") -> None:
        super().__init__(detail)


class InterventionConflictError(HelpdeskError):
    def __init__(self, detail: str = "Technician not found or violated intervention constraint") -> None:
        super().__init__(detail)


STATUS_BY_ERROR = {
    TicketNotFoundError: status.HTTP_404_NOT_FOUND,
    TechnicianNotFoundError: status.HTTP_404_NOT_FOUND,
    TicketConflictError: status.HTTP_409_CONFLICT,
    InterventionConflictError: status.HTTP_409_CONFLICT,
}


def register_error_handlers(app: FastAPI) -> None:
    """Registra la traduzione delle eccezioni di dominio in risposte HTTP JSON."""

    @app.exception_handler(HelpdeskError)
    def handle_helpdesk_error(request: Request, error: HelpdeskError) -> JSONResponse:
        code = STATUS_BY_ERROR.get(type(error), status.HTTP_400_BAD_REQUEST)
        return JSONResponse(status_code=code, content={"detail": str(error)})
