class Player:
    def __init__(self, hp, max_hp, inventory, x, y):
        self.hp = hp
        self.max_hp = max_hp
        self.inventory = inventory
        self.x = x
        self.y = y

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class Map:
    def __init__(self, data):
        self.data = [list(line) for line in data]

    def to_dict(self):
        return {"data": ["".join(row) for row in self.data]}

    @classmethod
    def from_dict(cls, data):
        return cls(data["data"])

    @classmethod
    def from_lines(cls, lines):
        """Cria um Map a partir de linhas de texto"""
        return cls(lines)
