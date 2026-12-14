"""Schemi Pydantic per le categorie dei ticket."""
from pydantic import BaseModel, ConfigDict


class CategoryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    category_id: int
    name: str
    parent_category_id: int | None
