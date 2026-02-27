import json
import tcod
from core.input_handler import InputHandler
from core.repository import LocalRepository
from core.models import Player, Map
from core.engine import Engine
from core.render import Renderer

SCREEN_WIDTH = 80
SCREEN_HEIGHT = 50
TITLE = "Meu Roguelike"


def main():
    original_map_repo = LocalRepository(base_path="maps", ext="txt")
    map_repo = LocalRepository(base_path="saves", ext="json")
    player_repo = LocalRepository(base_path="saves", ext="json")

    map_raw = map_repo.load("map_save")
    if map_raw:
        map_dict = json.loads(map_raw)
        game_map = Map.from_dict(map_dict)
    else:
        map_lines = original_map_repo.load("space")
        game_map = Map.from_lines(map_lines)

    player_raw = player_repo.load("player_save")

    player_data = (
        json.loads(player_raw)
        if player_raw
        else {"hp": 20, "max_hp": 20, "inventory": [], "x": 5, "y": 5}
    )

    player = Player.from_dict(player_data)
    engine = Engine(player, game_map)

    handler = InputHandler(engine, player_repo, map_repo)

    tileset = tcod.tileset.load_tilesheet(
        path="dejavu10x10_gs_tc.png",
        columns=32,
        rows=8,
        charmap=tcod.tileset.CHARMAP_TCOD,
    )

    with tcod.context.new(
        columns=SCREEN_WIDTH,
        rows=SCREEN_HEIGHT,
        tileset=tileset,
        title=TITLE,
        vsync=True,
    ) as context:
        root_console = tcod.Console(SCREEN_WIDTH, SCREEN_HEIGHT)

        while True:
            Renderer.render_all(root_console, engine)
            context.present(root_console)

            for event in tcod.event.wait():
                handler.handle_event(event)


if __name__ == "__main__":
    main()
