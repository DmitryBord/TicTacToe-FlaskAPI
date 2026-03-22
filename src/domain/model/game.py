import uuid

from src.domain.model.game_board import GameBoard
from src.domain.model.game_state import GameState
from src.domain.model.game_state_enum import GameStateEnum
from src.domain.model.move import Move
from src.domain.model.player import Player
from src.domain.model.position import Position
from src.domain.service.board_evaluator import BoardEvaluator


class Game:
    def __init__(self, board: GameBoard, player_x: Player, player_o: Player):
        self.id = uuid.uuid4()
        self.board = board
        self.player_x = player_x
        self.player_o = player_o
        self.current_player = player_x
        self.state = GameState()
        self.move_history: list[Move] = []

    def switch_player(self) -> None:
        if self.current_player == self.player_x:
            self.current_player = self.player_o
        else:
            self.current_player = self.player_x

    def validate_move(self, position: Position) -> bool:
        return self.state.state == GameStateEnum.ONGOING

    def check_game_over(self) -> GameState:
        winner = BoardEvaluator.check_winner(self.board.matrix)
        if winner == GameBoard.X:
            self.state.state = GameStateEnum.X_WON
        elif winner == GameBoard.O:
            self.state.state = GameStateEnum.O_WON
        elif BoardEvaluator.is_draw(self.board.matrix):
            self.state.state = GameStateEnum.DRAW
        else:
            self.state.state = GameStateEnum.ONGOING
        return self.state

    def make_move(self, position: Position) -> None:

        if not self.validate_move(position):
            raise ValueError("Invalid move")

        self.board.apply_move(position.x, position.y, self.current_player.symbol)
        self.move_history.append(Move(self.current_player, position, self.current_player.symbol))

        self.check_game_over()

        if self.state.state == GameStateEnum.ONGOING:
            self.switch_player()