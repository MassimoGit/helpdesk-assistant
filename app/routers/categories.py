"""Router di riferimento per la self-join ORM sulle categorie."""
from fastapi import APIRouter

from app.dependencies import SessionDep
from app.schemas import CategoryDetail
from app.services import categories as categories_service

router = APIRouter(prefix="/categories", tags=["categories - esempio self-join"])


@router.get("", summary="Esempio di self-join con relationship (padre e sottocategorie)")
def list_categories(session: SessionDep) -> list[CategoryDetail]:
    """Endpoint di riferimento: mostra la self-join via relationship autoreferenziale (remote_side)."""
    return categories_service.list_categories(session)
