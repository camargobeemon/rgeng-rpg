import os
from abc import ABC, abstractmethod


class IRepository(ABC):
    @abstractmethod
    def save(self, key: str, value: str) -> None:
        pass


class LocalRepositoryMap(IRepository):
    def __init__(self):
        os.makedirs("maps", exist_ok=True)

    def save(self, name: str, content: str) -> None:
        with open(f"maps/{name}.txt", "w", encoding="utf-8") as f:
            f.write(content)
