from flask import request, jsonify
from uuid import UUID

from src.datasource.repository.game_repository import GameRepository
from src.domain.model.game_state_enum import GameStateEnum
from src.domain.service.game_service_impl import GameService
from src.web.mapper.game_web_mapper import GameWebMapper


def register_routes(
        blueprint,
        repository: GameRepository,
        service: GameService
):
    """
    Регистрирует маршруты игрового модуля.
    Зависимости передаются извне (Repository, Service).
    """

    @blueprint.route("/<uuid:game_id>", methods=["POST"])
    def process_game(game_id: UUID):
        """
        POST /game/{UUID}

        Клиент отправляет обновлённое поле после своего хода.
        Сервер:
            - валидирует игру
            - делает ход компьютера
            - возвращает обновлённую игру
        """

        # Получаем игру из репозитория
        game = repository.get_game(str(game_id))
        if game is None:
            return jsonify({"error": "Game not found"}), 404

        # Получаем JSON из запроса
        data = request.get_json()
        if not data:
            return jsonify({"error": "Request body must contain JSON"}), 400

        try:
            # Преобразуем web → domain (обновляем поле)
            GameWebMapper.update_domain_from_web(game, data)

            # Проверяем корректность состояния игры
            service.validate_game_integrity(game)

            if game.state.state == GameStateEnum.ONGOING:
                ai_position = service.get_next_move(game)
                if ai_position:
                    game.make_move(ai_position)

            repository.save_game(game)

            # Преобразуем domain → web
            response_model = GameWebMapper.to_response(game)

            # return jsonify(response_model.to_dict()), 200
            return jsonify(response_model), 200

        except ValueError as e:
            return jsonify({"error": str(e)}), 400

        except Exception:
            return jsonify({"error": "Internal server error"}), 500

    # @blueprint.route("/new", methods=["POST"])
    # def create_game():
    #     from src.domain.model.game import Game
    #     from src.domain.model.game_board import GameBoard
    #     from src.domain.model.player import Player
    #     # Создаем сущности домена
    #     p1 = Player("Human", 1)  # X
    #     p2 = Player("AI", 2)  # O
    #     game = Game(GameBoard(), p1, p2)
    #
    #     # Используем твой репозиторий для сохранения
    #     repository.save_game(game)
    #
    #     return jsonify({
    #         "game_id": str(game.id),
    #         "board": game.board.matrix
    #     }), 201
