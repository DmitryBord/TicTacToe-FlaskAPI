import uuid

from src.datasource.model.game_board_ds import GameBoardDS
from src.datasource.model.game_ds import GameDS
from src.domain.model.game import Game
from src.domain.model.game_board import GameBoard
from src.domain.model.move import Move
from src.domain.model.position import Position


class GameMapper:

    @staticmethod
    def to_datasource(game: Game) -> GameDS:
        board_ds = GameBoardDS(size=game.board.size, matrix=[row[:] for row in game.board.matrix])
        move_history_ds = [{"x": m.position.x, "y": m.position.y, "symbol": m.symbol} for m in game.move_history]
        return GameDS(
            game_id=str(game.id),
            board=board_ds,
            current_player_symbol=game.current_player.symbol,
            move_history=move_history_ds
        )

    @staticmethod
    def to_domain(game_ds: GameDS, player_x, player_o) -> Game:
        board = GameBoard(size=game_ds.board.size)
        board.matrix = [row[:] for row in game_ds.board.matrix]
        game = Game(board=board, player_x=player_x, player_o=player_o)
        game.id = uuid.UUID(game_ds.game_id)
        game.current_player = player_x if game_ds.current_player_symbol == player_x.symbol else player_o
        game.move_history = []
        for move in game_ds.move_history:
            pos = Position(move["x"], move["y"])
            player = player_x if move["symbol"] == player_x.symbol else player_o
            game.move_history.append(Move(player, pos, move["symbol"]))
        return game
