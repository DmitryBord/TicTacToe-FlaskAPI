from enum import Enum


class GameStateEnum(Enum):
    ONGOING = "ongoing"
    X_WON = "x_won"
    O_WON = "o_won"
    DRAW = "draw"
