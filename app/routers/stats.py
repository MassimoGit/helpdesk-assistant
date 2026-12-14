"""Routes per le statistiche aggregate su clienti e ticket."""
from fastapi import APIRouter

from app.dependencies import SessionDep
from app.schemas import CustomerTicketStats
from app.services import stats as stats_service

router = APIRouter(prefix="/stats", tags=["stats"])


@router.get("/tickets-per-customer")
def tickets_per_customer(session: SessionDep) -> list[CustomerTicketStats]:
    return stats_service.tickets_per_customer(session)
