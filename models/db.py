from typing import Dict, Optional
from .models import Sheep

class FakeDB:
    def __init__(self):
        self.data: Dict[int, Sheep] = {
            1: Sheep(id=1, name="Spice", breed="Gotland", sex="ewe")
        }

    def get_sheep(self, sheep_id: int) -> Optional[Sheep]:
        return self.data.get(sheep_id)

    def add_sheep(self, sheep: Sheep) -> Sheep:
        if sheep.id in self.data:
            raise ValueError("duplicate")
        self.data[sheep.id] = sheep
        return sheep

    def update_sheep(self, sheep_id: int, sheep: Sheep) -> Sheep:
        self.data[sheep_id] = sheep
        return sheep

    def list_sheep(self):
        return list(self.data.values())

    def delete_sheep(self, sheep_id: int) -> bool:
        if sheep_id in self.data:
            del self.data[sheep_id]
            return True
        return False
