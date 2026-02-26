import os
from abc import ABC, abstractmethod


class IRepository(ABC):
    @abstractmethod
    def save(self, key: str, value: str) -> None:
        """Salva um valor sob uma chave (ID, nome de arquivo, etc)"""
        pass

    @abstractmethod
    def load(self, key: str) -> str:
        """Recupera um valor através da chave"""
        pass


class LocalRepository(IRepository):
    def __init__(self, base_path: str = "data", ext: str = "txt"):
        self.base_path = base_path
        self.ext = ext
        os.makedirs(self.base_path, exist_ok=True)

    def save(self, key: str, value: str) -> None:
        file_path = os.path.join(self.base_path, f"{key}.{self.ext}")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(value)

    def load(self, key: str) -> any:
        file_path = os.path.join(self.base_path, f"{key}.{self.ext}")
        if not os.path.exists(file_path):
            return None

        with open(file_path, "r", encoding="utf-8") as f:
            # Se for um ficheiro de mapa (.txt), usamos readlines
            if self.ext == "txt":
                return [line.strip() for line in f if line.strip()]
            return f.read()
