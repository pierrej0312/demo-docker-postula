import pytest
from fastapi.testclient import TestClient

from app.core.security import candidat_courant
from app.main import app
from app.profils.repository import depot_profils


@pytest.fixture
def client(depot):
    app.dependency_overrides[depot_profils] = lambda: depot
    yield TestClient(app)
    app.dependency_overrides.clear()


def connecte(candidat_id: str) -> None:
    app.dependency_overrides[candidat_courant] = lambda: candidat_id


def test_c1_enregistrer_puis_lire_mon_profil(client):
    connecte("camille")
    reponse = client.put(
        "/profils/moi",
        json={
            "metier_vise": "Développeur Python",
            "competences": ["Python", "FastAPI", "SQL"],
        },
    )
    assert reponse.status_code == 200

    reponse = client.get("/profils/moi")

    assert reponse.status_code == 200
    assert reponse.json()["metier_vise"] == "Développeur Python"
    assert reponse.json()["competences"] == ["Python", "FastAPI", "SQL"]


def test_c2_sans_metier_vise_422_et_rien_enregistre(client, depot):
    connecte("camille")

    reponse = client.put(
        "/profils/moi",
        json={"metier_vise": "", "competences": ["Python"]},
    )

    assert reponse.status_code == 422
    assert depot.profils == {}


def test_c3_le_profil_d_un_autre_reste_invisible(client):
    connecte("camille")
    client.put(
        "/profils/moi",
        json={"metier_vise": "Développeur Python", "competences": []},
    )

    connecte("alex")
    reponse = client.get("/profils/moi")

    assert reponse.status_code == 404
    assert "Développeur Python" not in reponse.text


def test_sans_connexion_401(client):
    reponse = client.get("/profils/moi")

    assert reponse.status_code == 401


def test_c4_impossible_d_ecrire_dans_le_profil_d_un_autre(client, depot):
    connecte("alex")
    client.put(
        "/profils/moi",
        json={"metier_vise": "Data analyst", "competences": ["SQL"]},
    )

    connecte("camille")
    reponse = client.put(
        "/profils/moi",
        json={
            "candidat_id": "alex",
            "metier_vise": "Pirate",
            "competences": [],
        },
    )

    assert reponse.status_code == 422
    assert depot.profils["alex"].metier_vise == "Data analyst"
    assert "camille" not in depot.profils
