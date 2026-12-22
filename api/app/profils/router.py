from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import candidat_courant
from app.profils import service
from app.profils.repository import depot_profils
from app.profils.schemas import Profil, ProfilEntree
from app.profils.service import DepotProfils, ProfilIntrouvable

router = APIRouter(prefix="/profils", tags=["profils"])
_CANDIDAT_COURANT = Depends(candidat_courant)
_DEPOT_PROFILS = Depends(depot_profils)


@router.put("/moi", response_model=Profil)
def enregistrer_mon_profil(
    entree: ProfilEntree,
    candidat_id: str = _CANDIDAT_COURANT,
    depot: DepotProfils = _DEPOT_PROFILS,
) -> Profil:
    return service.enregistrer_profil(depot, candidat_id, entree)


@router.get("/moi", response_model=Profil)
def lire_mon_profil(
    candidat_id: str = _CANDIDAT_COURANT,
    depot: DepotProfils = _DEPOT_PROFILS,
) -> Profil:
    try:
        return service.lire_profil(depot, candidat_id)
    except ProfilIntrouvable as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profil introuvable",
        ) from exc
