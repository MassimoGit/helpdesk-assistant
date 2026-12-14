"""Schemi Pydantic per gli interventi svolti sui ticket."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.technicians import TechnicianRead


class InterventionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    intervention_id: int
    started_at: datetime
    minutes: int
    note: str | None
    technician: TechnicianRead
