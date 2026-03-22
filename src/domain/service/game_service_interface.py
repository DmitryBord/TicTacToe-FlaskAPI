from abc import ABC, abstractmethod

from src.domain.model.game import Game
from src.domain.model.game_state import GameState
from src.domain.model.position import Position


class IGameService(ABC):

    @abstractmethod
    def get_next_move(self, game: Game) -> Position:
        """
        Возвращает лучший ход для текущего игрока
        на основе алгоритма Минимакс.
        """
        pass

    @abstractmethod
    def validate_game_integrity(self, game: Game) -> bool:
        """
        Проверяет, что игровое поле не было изменено
        вне истории ходов.
        """
        pass

    @abstractmethod
    def check_game_over(self, game: Game) -> GameState:
        """
        Возвращает текущее состояние игры.
        Делегирует вызов в Game.
        """
        pass
