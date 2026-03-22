from src.domain.model.player import Player
from src.domain.model.position import Position


class Move:
    def __init__(self, player: Player, position: Position, symbol: int):
        self.player = player
        self.position = position
        self.symbol = symbol
