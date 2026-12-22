from app.profils.schemas import Profil


class _DepotProfilsMemoire:
    def __init__(self) -> None:
        self._profils: dict[str, Profil] = {}

    def trouver(self, candidat_id: str) -> Profil | None:
        return self._profils.get(candidat_id)

    def enregistrer(self, profil: Profil) -> Profil:
        self._profils[profil.candidat_id] = profil
        return profil


_depot_profils = _DepotProfilsMemoire()


def depot_profils() -> _DepotProfilsMemoire:
    return _depot_profils
