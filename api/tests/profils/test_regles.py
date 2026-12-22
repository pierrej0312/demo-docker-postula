import pytest
from pydantic import ValidationError

from app.profils.schemas import ProfilEntree


def test_c4_le_client_ne_peut_pas_imposer_l_identite():
    with pytest.raises(ValidationError):
        ProfilEntree(
            metier_vise="Développeur Python",
            competences=[],
            candidat_id="alex",
        )


def test_c5_competences_nettoyees_et_dedoublonnees():
    entree = ProfilEntree(
        metier_vise="Développeur Python",
        competences=["  Python ", "python", "FastAPI", "PYTHON", "SQL "],
    )

    assert entree.competences == ["Python", "FastAPI", "SQL"]


def test_c6_metier_vise_de_100_caracteres_accepte():
    ProfilEntree(metier_vise="a" * 100, competences=[])


def test_c6_metier_vise_de_101_caracteres_refuse():
    with pytest.raises(ValidationError):
        ProfilEntree(metier_vise="a" * 101, competences=[])


def test_c6_vingt_competences_acceptees():
    ProfilEntree(
        metier_vise="Développeur Python",
        competences=[f"competence {i}" for i in range(20)],
    )


def test_c6_vingt_et_une_competences_refusees():
    with pytest.raises(ValidationError):
        ProfilEntree(
            metier_vise="Développeur Python",
            competences=[f"competence {i}" for i in range(21)],
        )


def test_c6_competence_de_50_caracteres_acceptee():
    ProfilEntree(metier_vise="Développeur Python", competences=["a" * 50])


def test_c6_competence_de_51_caracteres_refusee():
    with pytest.raises(ValidationError):
        ProfilEntree(metier_vise="Développeur Python", competences=["a" * 51])
