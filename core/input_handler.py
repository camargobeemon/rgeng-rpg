import json
import tcod.event


class InputHandler:
    def __init__(self, engine, player_repo, map_repo):
        self.engine = engine
        self.player_repo = player_repo
        self.map_repo = map_repo

    def handle_event(self, event: tcod.event.Event):
        if isinstance(event, tcod.event.Quit):
            raise SystemExit()

        if isinstance(event, tcod.event.KeyDown):
            return self._handle_keydown(event)

    def _handle_move(self, key):
        if key in (tcod.event.K_UP, tcod.event.K_w):
            self.engine.handle_move(0, -1)
        elif key in (tcod.event.K_DOWN, tcod.event.K_s):
            self.engine.handle_move(0, 1)
        elif key in (tcod.event.K_LEFT, tcod.event.K_a):
            self.engine.handle_move(-1, 0)
        elif key in (tcod.event.K_RIGHT, tcod.event.K_d):
            self.engine.handle_move(1, 0)

    def _handle_system(self, key):
        if key == tcod.event.K_ESCAPE:
            self._save_game()
            raise SystemExit()
        elif key == tcod.event.K_o:
            self._save_game()

    def _handle_keydown(self, event):
        key = event.sym

        # Movimentação
        if key in (
            tcod.event.K_UP,
            tcod.event.K_DOWN,
            tcod.event.K_LEFT,
            tcod.event.K_RIGHT,
            tcod.event.K_w,
            tcod.event.K_a,
            tcod.event.K_s,
            tcod.event.K_d,
        ):
            self._handle_move(key)

        # Sistema
        elif key in (tcod.event.K_ESCAPE, tcod.event.K_o):
            self._handle_system(key)

    def _save_game(self):
        # Salva o player
        player_data = json.dumps(self.engine.player.to_dict())
        self.player_repo.save("player_save", player_data)

        # Salva o mapa
        map_data = json.dumps(self.engine.map.to_dict())
        self.map_repo.save("map_save", map_data)

        self.engine.log_messages.append("Jogo salvo!")
