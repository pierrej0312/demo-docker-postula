from typing import Protocol

from app.profils.schemas import Profil, ProfilEntree


class DepotProfils(Protocol):
    def trouver(self, candidat_id: str) -> Profil | None: ...

    def enregistrer(self, profil: Profil) -> Profil: ...


class ProfilIntrouvable(LookupError):
    pass


def enregistrer_profil(
    depot: DepotProfils,
    candidat_id: str,
    entree: ProfilEntree,
) -> Profil:
    profil = Profil(
        candidat_id=candidat_id,
        metier_vise=entree.metier_vise,
        competences=entree.competences,
    )
    return depot.enregistrer(profil)


def lire_profil(depot: DepotProfils, candidat_id: str) -> Profil:
    profil = depot.trouver(candidat_id)
    if profil is None:
        raise ProfilIntrouvable(candidat_id)
    return profil
