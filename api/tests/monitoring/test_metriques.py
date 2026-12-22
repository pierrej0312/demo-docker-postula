import pytest
from fastapi.testclient import TestClient

from app.core.security import candidat_courant
from app.main import app
from app.profils.repository import depot_profils


class DepotMemoire:
    def __init__(self):
        self.profils = {}

    def trouver(self, candidat_id):
        return self.profils.get(candidat_id)

    def enregistrer(self, profil):
        self.profils[profil.candidat_id] = profil
        return profil


@pytest.fixture
def client():
    depot = DepotMemoire()
    app.dependency_overrides[depot_profils] = lambda: depot
    app.dependency_overrides[candidat_courant] = lambda: "camille.martin"
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_c3_aucune_donnee_personnelle_dans_les_metriques(client):
    client.put("/profils/moi", json={"metier_vise": "Développeur Python", "competences": ["Cobol"]})
    client.get("/profils/moi")
    reponse = client.get("/metrics")
    assert reponse.status_code == 200
    assert 'handler="/profils/moi"' in reponse.text  # la route est bien mesurée
    assert "camille.martin" not in reponse.text
    assert "Développeur Python" not in reponse.text
    assert "Cobol" not in reponse.text


def test_c3_une_adresse_inconnue_ne_cree_pas_de_serie(client):
    for i in range(3):
        client.get(f"/profils/{i}-inconnu")
    reponse = client.get("/metrics")
    assert reponse.status_code == 200
    assert "-inconnu" not in reponse.text


def test_c4_les_metriques_ne_sont_pas_dans_l_openapi(client):
    assert "/metrics" not in client.get("/openapi.json").json()["paths"]