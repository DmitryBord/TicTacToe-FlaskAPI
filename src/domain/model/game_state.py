from src.domain.model.game_state_enum import GameStateEnum


class GameState:
    def __init__(self, state: GameStateEnum = GameStateEnum.ONGOING):
        if not isinstance(state, GameStateEnum):
            raise ValueError("Invalid game state")
        self.state: GameStateEnum = state
