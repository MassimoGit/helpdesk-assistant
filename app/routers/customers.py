"""Router FastAPI per la consultazione dei clienti."""
from fastapi import APIRouter

from app.dependencies import SessionDep
from app.schemas import CustomerDetail
from app.services import customers as customers_service

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("")
def list_customers(session: SessionDep) -> list[CustomerDetail]:
    return customers_service.list_customers(session)
