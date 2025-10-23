from fastapi import FastAPI, HTTPException, status
from models.models import Sheep
from models.db import FakeDB

app = FastAPI()
db = FakeDB()

@app.get("/")
def home():
    return {"message": "Welcome to the Sheep Compendium!"}

@app.get("/sheep/{sheep_id}")
def get_sheep(sheep_id: int):
    sheep = db.get_sheep(sheep_id)
    if not sheep:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return sheep.model_dump()

@app.post("/sheep", status_code=status.HTTP_201_CREATED)
def add_sheep(sheep: Sheep):
    try:
        created = db.add_sheep(sheep)
        return created.model_dump()
    except ValueError:
        raise HTTPException(status_code=400, detail="Sheep with this ID already exists")

@app.get("/sheep")
def read_all_sheep():
    return [s.model_dump() for s in db.list_sheep()]
@app.put("/sheep/{sheep_id}")
def update_sheep(sheep_id: int, sheep: Sheep):
    existing = db.get_sheep(sheep_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Sheep not found")
    if sheep.id != sheep_id:
        raise HTTPException(status_code=400, detail="ID mismatch")
    updated = db.update_sheep(sheep_id, sheep)
    return updated.model_dump()
@app.delete("/sheep/{sheep_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sheep(sheep_id: int):
    ok = db.delete_sheep(sheep_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Sheep not found")
    return
