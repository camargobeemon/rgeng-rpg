from core.config import TILE_CONFIG, PLAYER_CONFIG

SCREEN_WIDTH = 80
SCREEN_HEIGHT = 50


class Renderer:
    def _render_status(console, engine):
        header_x = 0
        header_y = 0
        height = 3
        console.draw_frame(
            header_x,
            header_y,
            SCREEN_WIDTH,
            height,
            title="Status",
        )

        hp = f"HP: {engine.player.hp}/{engine.player.max_hp}"
        position = f"x/y: ({engine.player.x}, {engine.player.y})"

        console.print(
            header_x + 1,
            header_y + 1,
            f"{hp} | {position}",
        )

    def _render_player(console, engine):
        console.print(
            engine.player.x + 2,
            engine.player.y + 4,
            PLAYER_CONFIG["symbol"],
            fg=PLAYER_CONFIG["color"],
        )

    def _render_commands(console):
        side_x = 50
        side_y = 3
        console.draw_frame(
            side_x,
            side_y,
            SCREEN_WIDTH - side_x,
            SCREEN_HEIGHT - 13,
            title="Comandos",
        )
        console.print(side_x + 1, side_y + 2, "Use as W/S/A/D para mover")
        console.print(side_x + 1, side_y + 3, "Pressione 'O' para salvar")
        console.print(side_x + 1, side_y + 4, "Pressione 'ESC' para sair")

    @classmethod
    def _render_logs(cls, console, engine):
        log_y = SCREEN_HEIGHT - 10
        log_x = 0
        console.draw_frame(log_x, log_y, SCREEN_WIDTH, 10, title="Logs")
        for i, msg in enumerate(engine.log_messages[-7:]):
            console.print(log_x + 1, log_y + 1 + i, f"> {msg}")

    @classmethod
    def render_all(cls, console, engine):
        console.clear()

        # Renderiza Mapa
        for y, line in enumerate(engine.map.data):
            for x, char in enumerate(line):
                # Obter cor da configuração, com fallback para branco
                color = TILE_CONFIG.get(char, {}).get("color", (255, 255, 255))
                console.print(x + 2, y + 4, char, fg=color)

        # Renderiza Jogador
        cls._render_player(console, engine)

        # Renderiza Status
        cls._render_status(console, engine)

        # Renderiza Comandos
        cls._render_commands(console)

        # Renderiza Logs
        cls._render_logs(console, engine)
