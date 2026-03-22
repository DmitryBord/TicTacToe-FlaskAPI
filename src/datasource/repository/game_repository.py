from src.datasource.model.game_storage import GameStorage
from src.domain.model.game import Game


class GameRepository:
    def __init__(self, storage: GameStorage):
        self._storage = storage

    def save_game(self, game: Game) -> None:
        """
        Сохраняет объект Game в хранилище.
        """
        self._storage.add_game(game)

    def get_game(self, game_id: str) -> Game | None:
        """
        Возвращает объект Game по UUID.
        """
        return self._storage.get_game(game_id)

    def remove_game(self, game_id: str) -> None:
        """Удаляет игру из хранилища по UUID"""
        self._storage.remove_game(game_id)

    def list_games(self) -> list[Game]:
        """Возвращает все текущие игры"""
        return self._storage.list_games()
