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
