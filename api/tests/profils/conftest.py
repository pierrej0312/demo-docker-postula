import pytest

from app.profils.schemas import Profil


class FauxDepot:
    """Dépôt en mémoire pour les tests : remplace la base de données."""

    def __init__(self) -> None:
        self.profils: dict[str, Profil] = {}

    def trouver(self, candidat_id: str) -> Profil | None:
        return self.profils.get(candidat_id)

    def enregistrer(self, profil: Profil) -> Profil:
        self.profils[profil.candidat_id] = profil
        return profil


@pytest.fixture
def depot() -> FauxDepot:
    return FauxDepot()
