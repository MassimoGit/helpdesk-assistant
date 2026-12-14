"""Schemi Pydantic per i clienti dell'helpdesk."""
from pydantic import BaseModel, ConfigDict


class CustomerRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    customer_id: int
    company_name: str
    city: str
    sector: str
    plan: str
