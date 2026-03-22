from src.datasource.repository.game_repository import GameRepository
from src.domain.service.game_service_impl import GameService
from src.datasource.model.game_storage import GameStorage


class Container:

    _storage_instance: GameStorage | None = None
    _repository_instance: GameRepository | None = None
    _service_instance: GameService | None = None

    @classmethod
    def storage(cls) -> GameStorage:
        if cls._storage_instance is None:
            cls._storage_instance = GameStorage()  # singleton
        return cls._storage_instance

    @classmethod
    def repository(cls) -> GameRepository:
        if cls._repository_instance is None:
            cls._repository_instance = GameRepository(cls.storage())
        return cls._repository_instance

    @classmethod
    def service(cls) -> GameService:
        if cls._service_instance is None:
            cls._service_instance = GameService(cls.repository())
        return cls._service_instance
