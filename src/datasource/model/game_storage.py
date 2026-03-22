from __future__ import annotations

import threading
from typing import Dict

from src.domain.model.game import Game


class GameStorage:

    def __init__(self):
        self._games: Dict[str, Game] = {}
        self._lock = threading.Lock()

    def add_game(self, game: Game) -> None:
        """Добавляет новую игру в хранилище"""
        with self._lock:
            self._games[str(game.id)] = game

    def get_game(self, game_id: str) -> Game | None:
        """Возвращает игру по UUID"""
        with self._lock:
            return self._games.get(game_id)

    def remove_game(self, game_id: str) -> None:
        """Удаляет игру по UUID"""
        with self._lock:
            if game_id in self._games:
                del self._games[game_id]

    def list_games(self) -> list[Game]:
        """Возвращает список всех игр"""
        with self._lock:
            return list(self._games.values())
