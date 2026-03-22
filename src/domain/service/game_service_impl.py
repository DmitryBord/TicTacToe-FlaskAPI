from src.domain.model.game import Game
from src.domain.model.position import Position
from src.domain.service.game_service_interface import IGameService
from src.domain.service.board_evaluator import BoardEvaluator


class GameService(IGameService):
    def __init__(self, repository):
        self.repository = repository

    def get_next_move(self, game: Game) -> Position:
        ai_symbol = game.current_player.symbol
        best_score = -float("inf")
        best_move = None

        board = [row[:] for row in game.board.matrix]
        size = game.board.size

        for y in range(size):
            for x in range(size):
                if board[y][x] == 0:
                    board[y][x] = ai_symbol

                    score = self._minimax(
                        board=board,
                        is_maximizing=False,
                        ai_symbol=ai_symbol,
                        # depth=0
                    )

                    board[y][x] = 0

                    if score > best_score:
                        best_score = score
                        best_move = Position(x, y)

        return best_move

    def _minimax(self, board, is_maximizing, ai_symbol):
        winner = BoardEvaluator.check_winner(board)

        if winner == ai_symbol:
            return 1
        elif winner is not None:
            return -1
        elif BoardEvaluator.is_draw(board):
            return 0

        # if depth > 1:
        #     return 0

        opponent = 1 if ai_symbol == 2 else 2
        size = len(board)

        if is_maximizing:
            best_score = -float("inf")
            for y in range(size):
                for x in range(size):
                    if board[y][x] == 0:
                        board[y][x] = ai_symbol
                        score = self._minimax(board, False, ai_symbol)
                        # score = self._minimax(board, True, ai_symbol, depth + 1)
                        board[y][x] = 0
                        best_score = max(best_score, score)
            return best_score
        else:
            best_score = float("inf")
            for y in range(size):
                for x in range(size):
                    if board[y][x] == 0:
                        board[y][x] = opponent
                        score = self._minimax(board, True, ai_symbol)
                        # score = self._minimax(board, True, ai_symbol, depth + 1)
                        board[y][x] = 0
                        best_score = min(best_score, score)
            return best_score

    def validate_game_integrity(self, game: Game) -> bool:
        size = game.board.size
        reconstructed = [[0] * size for _ in range(size)]

        for move in game.move_history:
            x = move.position.x
            y = move.position.y

            if reconstructed[y][x] != 0:
                return False

            reconstructed[y][x] = move.symbol

        return reconstructed == game.board.matrix

    def check_game_over(self, game: Game):
        return game.check_game_over()
