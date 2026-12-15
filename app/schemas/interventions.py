"""Schemi Pydantic per gli interventi svolti sui ticket."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.technicians import TechnicianRead


class InterventionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    intervention_id: int
    started_at: datetime
    minutes: int
    note: str | None
    technician: TechnicianRead


class InterventionCreate(BaseModel):
    technician_id: int
    started_at: datetime
    minutes: int = Field(gt=0)
    note: str | None = None
