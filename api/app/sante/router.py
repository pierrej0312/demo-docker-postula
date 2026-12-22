from fastapi import APIRouter

router = APIRouter(tags=["santé"])


@router.get("/sante")
def sante() -> dict[str, str]:
    return {"statut": "ok"}
