"""Schemi Pydantic per le categorie dei ticket."""
from pydantic import BaseModel, ConfigDict


class CategoryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    category_id: int
    name: str
    parent_category_id: int | None


class CategoryDetail(CategoryRead):
    """Schema di riferimento per la self-join: usa CategoryRead piatto per evitare ricorsioni."""

    parent: CategoryRead | None
    children: list[CategoryRead]
