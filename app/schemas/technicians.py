"""Schemi Pydantic per i tecnici dell'helpdesk."""
from pydantic import BaseModel, ConfigDict


class TechnicianRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    technician_id: int
    first_name: str
    last_name: str
    role: str


class TechnicianAssign(BaseModel):
    technician_id: int | None
