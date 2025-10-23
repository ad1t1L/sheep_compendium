import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_sheep_by_id():
    response = client.get("/sheep/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_update_sheep_data():
    sheep_data = {"id": 10, "name": "Daisy", "breed": "Babydoll", "sex": "ewe"}
    r = client.post("/sheep", json=sheep_data)
    assert r.status_code == 201
    assert r.json() == sheep_data

    v = client.get("/sheep/10")
    assert v.status_code == 200
    assert v.json() == sheep_data
def test_read_all_sheep():
    r = client.get("/sheep")
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body, list)
    assert any(item["id"] == 1 and item["name"] == "Spice" for item in body)
def test_update_sheep():
    r_create = client.post("/sheep", json={"id": 20, "name": "Poppy", "breed": "Suffolk", "sex": "ewe"})
    assert r_create.status_code == 201

    updated = {"id": 20, "name": "Poppy", "breed": "Suffolk", "sex": "ram"}
    r_update = client.put("/sheep/20", json=updated)
    assert r_update.status_code == 200
    assert r_update.json() == updated

    r_get = client.get("/sheep/20")
    assert r_get.status_code == 200
    assert r_get.json() == updated
def test_delete_sheep():
    r_create = client.post("/sheep", json={"id": 30, "name": "Willow", "breed": "Merino", "sex": "ewe"})
    assert r_create.status_code == 201

    r_del = client.delete("/sheep/30")
    assert r_del.status_code == 204

    r_get = client.get("/sheep/30")
    assert r_get.status_code == 404
