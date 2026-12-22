from fastapi.testclient import TestClient

from app.main import app


def test_sante_repond_ok():
    # Étant donné l'API démarrée, quand on appelle /sante, alors elle répond 200 et {"statut": "ok"}
    client = TestClient(app)
    reponse = client.get("/sante")
    assert reponse.status_code == 200
    assert reponse.json() == {"statut": "ok"}