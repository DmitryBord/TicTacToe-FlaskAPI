from flask import Blueprint
from src.datasource.repository.game_repository import GameRepository
from src.domain.service.game_service_impl import GameService


def create_game_module(
    repository: GameRepository,
    service: GameService
) -> Blueprint:
    """
    Фабрика Blueprint для игрового модуля.

    Принимает зависимости извне (Repository и Service),
    чтобы не создавать их внутри web-слоя.
    """

    game_blueprint = Blueprint(
        name="game_module",
        import_name=__name__,
        url_prefix="/game"
    )

    # Импорт маршрутов внутри функции,
    # чтобы избежать циклических зависимостей
    from src.web.route.game_route import register_routes

    register_routes(game_blueprint, repository, service)

    return game_blueprint


