from src.datasource.model.game_board_ds import GameBoardDS


class GameDS:
    def __init__(self, game_id: str, board: GameBoardDS, current_player_symbol: int, move_history: list[dict]):
        self.game_id = game_id
        self.board = board
        self.current_player_symbol = current_player_symbol
        self.move_history = move_history  # list of dicts: {"x": int, "y": int, "symbol": int}