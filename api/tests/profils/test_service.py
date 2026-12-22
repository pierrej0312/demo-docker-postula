import pytest
from pydantic import ValidationError

from app.profils import service
from app.profils.schemas import ProfilEntree


def test_c1_creer_un_profil_puis_le_relire(depot):
    entree = ProfilEntree(
        metier_vise="Développeur Python",
        competences=["Python", "FastAPI", "SQL"],
    )
    service.enregistrer_profil(depot, "camille", entree)

    profil = service.lire_profil(depot, "camille")

    assert profil.metier_vise == "Développeur Python"
    assert profil.competences == ["Python", "FastAPI", "SQL"]


def test_c2_metier_vise_vide_refuse():
    with pytest.raises(ValidationError):
        ProfilEntree(metier_vise="", competences=["Python"])


def test_c2_metier_vise_fait_d_espaces_refuse():
    with pytest.raises(ValidationError):
        ProfilEntree(metier_vise="   ", competences=[])


def test_c3_un_candidat_ne_lit_pas_le_profil_d_un_autre(depot):
    entree = ProfilEntree(metier_vise="Développeur Python", competences=[])
    service.enregistrer_profil(depot, "camille", entree)

    with pytest.raises(service.ProfilIntrouvable):
        service.lire_profil(depot, "alex")


def test_enregistrer_deux_fois_met_a_jour_sans_doublon(depot):
    premier = ProfilEntree(metier_vise="Développeur Python", competences=[])
    second = ProfilEntree(metier_vise="Data analyst", competences=["SQL"])
    service.enregistrer_profil(depot, "camille", premier)
    service.enregistrer_profil(depot, "camille", second)

    profil = service.lire_profil(depot, "camille")

    assert profil.metier_vise == "Data analyst"
    assert len(depot.profils) == 1
