# import uuid
# from enum import Enum
#
# from src.domain.service.board_evaluator import BoardEvaluator
#
#
# class GameStateEnum(Enum):
#     ONGOING = "ongoing"
#     X_WON = "x_won"
#     O_WON = "o_won"
#     DRAW = "draw"
#
#
# class Position:
#     def __init__(self, x, y):
#         self.x: int = x
#         self.y: int = y
#
#
# class GameBoard:
#     X = 1
#     O = 2
#
#     def __init__(self, size: int = 3):
#         self.size = size
#         self.matrix = [[0] * size for _ in range(size)]
#         # self._winner: int | None = None
#
#     def is_cell_empty(self, x: int, y: int) -> bool:
#         return self.matrix[y][x] == 0
#
#     def apply_move(self, x: int, y: int, player_symbol: int) -> None:
#         if self.is_cell_empty(x, y):
#             self.matrix[y][x] = player_symbol
#             # self._winner = None
#         else:
#             raise ValueError("Cell is already occupied")
#
#
# class Player:
#     def __init__(self, name: str, symbol: int):
#         self.name = name
#         self.symbol = symbol
#
#
# class Move:
#     def __init__(self, player: Player, position: Position, symbol: int):
#         self.player = player
#         self.position = position
#         self.symbol = symbol
#
#
# class GameState:
#     def __init__(self, state: GameStateEnum = GameStateEnum.ONGOING):
#         if not isinstance(state, GameStateEnum):
#             raise ValueError("Invalid game state")
#         self.state: GameStateEnum = state
#
#
# class Game:
#     def __init__(self, board: GameBoard, player_x: Player, player_o: Player):
#         self.id = uuid.uuid4()
#         self.board = board
#         self.player_x = player_x
#         self.player_o = player_o
#         self.current_player = player_x
#         self.state = GameState()
#         self.move_history: list[Move] = []
#
#     def switch_player(self) -> None:
#         if self.current_player == self.player_x:
#             self.current_player = self.player_o
#         else:
#             self.current_player = self.player_x
#
#     def validate_move(self, position: Position) -> bool:
#         return self.state.state == GameStateEnum.ONGOING
#
#     def check_game_over(self) -> GameState:
#         winner = BoardEvaluator.check_winner(self.board.matrix)
#         if winner == GameBoard.X:
#             self.state.state = GameStateEnum.X_WON
#         elif winner == GameBoard.O:
#             self.state.state = GameStateEnum.O_WON
#         elif BoardEvaluator.is_draw(self.board.matrix):
#             self.state.state = GameStateEnum.DRAW
#         else:
#             self.state.state = GameStateEnum.ONGOING
#         return self.state
#
#     def make_move(self, position: Position) -> None:
#
#         if not self.validate_move(position):
#             raise ValueError("Invalid move")
#
#         self.board.apply_move(position.x, position.y, self.current_player.symbol)
#         self.move_history.append(Move(self.current_player, position, self.current_player.symbol))
#
#         self.check_game_over()
#
#         if self.state.state == GameStateEnum.ONGOING:
#             self.switch_player()
