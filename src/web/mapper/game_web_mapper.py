from typing import Dict, Any

from src.domain.model.game import Game
from src.domain.model.game_state_enum import GameStateEnum
from src.domain.model.position import Position


class GameWebMapper:

    @staticmethod
    def to_response(game: Game) -> Dict[str, Any]:
        """
        Преобразует доменную модель Game в JSON-ответ
        """
        return {
            "id": str(game.id),
            "board": game.board.matrix,
            "current_player": game.current_player.symbol,
            "state": game.state.state.name,
            "move_history": [
                {
                    "player": move.player.symbol,
                    "position": {
                        "x": move.position.x,
                        "y": move.position.y,
                    },
                    "symbol": move.symbol,
                }
                for move in game.move_history
            ],
        }

    @staticmethod
    def from_move_request(data: Dict[str, Any]) -> Position:
        """
        Преобразует входящий JSON в объект Position
        Ожидаемый формат:
        {
            "x": 1,
            "y": 2
        }
        """
        return Position(
            x=data.get("x"),
            y=data.get("y"),
        )

    @staticmethod
    def update_domain_from_web(game: Game, data: dict) -> None:
        """
        Обновляет объект Game на основе данных от клиента.
        Ожидаемый формат JSON:
        {
            "move": {
                "x": int,
                "y": int
            }
        }
        """
        if "move" not in data:
            raise ValueError("Missing 'move' field in request")

        move_data = data["move"]

        # Преобразуем в Position
        position = Position(
            x=move_data.get("x"),
            y=move_data.get("y")
        )

        # Проверка корректности координат
        if position.x is None or position.y is None:
            raise ValueError("Move must contain 'x' and 'y'")

        if not (0 <= position.x < game.board.size) or not (0 <= position.y < game.board.size):
            raise ValueError("Move coordinates out of board range")

        # Проверяем, что клетка пуста
        if not game.board.is_cell_empty(position.x, position.y):
            raise ValueError("Cell is already occupied")

        # Проверка, что игра не завершена
        if game.state.state != GameStateEnum.ONGOING:
            raise ValueError("Game is already finished")

        # Выполняем ход пользователя
        game.make_move(position)