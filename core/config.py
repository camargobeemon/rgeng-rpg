"""
Configuração centralizada de símbolos, cores e ações do jogo.
"""

# Configuração de símbolos do mapa com suas propriedades
TILE_CONFIG = {
    # Piso vazio
    ".": {
        "color": (50, 50, 50),
        "description": "Piso vazio",
        "action": None,
    },
    # Parede
    "#": {
        "color": (200, 200, 200),
        "description": "Parede",
        "action": None,
    },
    # Tesouro
    "$": {
        "color": (255, 215, 0),
        "description": "Tesouro",
        "action": "collect_treasure",
        "action_message": "Você coletou um tesouro brilhante!",
    },
    # Porta fechada (precisa de chave)
    "+": {
        "color": (139, 69, 19),
        "description": "Porta fechada",
        "action": "open_locked_door",
        "locked_message": "A porta está fechada. Você precisa de uma chave.",
        "action_message": "Você abriu a porta com a chave!",
    },
    # Porta aberta
    "/": {
        "color": (101, 50, 15),
        "description": "Porta aberta",
        "action": None,
    },
}

# Configuração do jogador
PLAYER_CONFIG = {
    "symbol": "@",
    "color": (0, 255, 0),
    "description": "Jogador",
}

# Mensagens iniciais
WELCOME_MESSAGE = "Bem-vindo!"
