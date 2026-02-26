class Engine:
    def __init__(self, player, map_data):
        self.player = player
        self.map_data = [list(line) for line in map_data]
        self.log_messages = ["Bem-vindo!"]

        self.interactions = {
            "$": self._on_collect_treasure,
            "+": self._on_open_door,
        }

    def handle_move(self, dx, dy):
        new_x, new_y = self.player.x + dx, self.player.y + dy

        if self._is_walkable(new_x, new_y):
            tile = self.map_data[new_y][new_x]

            if tile in self.interactions:
                self.interactions[tile](new_x, new_y)

            if self._is_walkable(new_x, new_y):
                self.player.x, self.player.y = new_x, new_y

    def _is_walkable(self, x, y):
        return (
            0 <= y < len(self.map_data)
            and 0 <= x < len(self.map_data[y])
            and self.map_data[y][x] != "#"
        )

    def _check_interactable(self, x, y):
        char = self.map_data[y][x]
        if char == "$":
            self.log_messages.append("Voce encontrou um tesouro!")

    def _on_collect_treasure(self, x, y):
        self.player.inventory.append("Tesouro")
        self.map_data[y][x] = "."
        self.log_messages.append("Você coletou um tesouro brilhante!")

    def _on_open_door(self, x, y):
        self.map_data[y][x] = "/"
        self.log_messages.append("Você abriu uma porta pesada.")
