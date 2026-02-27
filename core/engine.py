from core.config import TILE_CONFIG, WELCOME_MESSAGE


class Engine:
    def __init__(self, player, game_map):
        self.player = player
        self.map = game_map
        self.log_messages = [WELCOME_MESSAGE]

    def handle_move(self, dx, dy):
        new_x, new_y = self.player.x + dx, self.player.y + dy

        if self._is_walkable(new_x, new_y):
            tile = self.map.data[new_y][new_x]

            if tile not in TILE_CONFIG.keys():
                self.log_messages.append(
                    f"Você não pode andar sobre o tile '{tile}'",
                )
                return

            action = TILE_CONFIG[tile].get("action")
            if action and hasattr(self, action):
                if getattr(self, action)(new_x, new_y) is False:
                    return

            self.player.x, self.player.y = new_x, new_y

    def _is_walkable(self, x, y):
        return (
            0 <= y < len(self.map.data)
            and 0 <= x < len(self.map.data[y])
            and self.map.data[y][x] != "#"
        )

    def collect_treasure(self, x, y):
        self.player.inventory.append("Tesouro")
        self.map.data[y][x] = "."
        self.log_messages.append(TILE_CONFIG["$"]["action_message"])

    def open_locked_door(self, x, y):
        if "Chave" in self.player.inventory:
            self.player.inventory.remove("Chave")
            self.map.data[y][x] = "/"
            self.log_messages.append(TILE_CONFIG["+"]["action_message"])
        else:
            self.log_messages.append(TILE_CONFIG["+"]["locked_message"])
            return False
