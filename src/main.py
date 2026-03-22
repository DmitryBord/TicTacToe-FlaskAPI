from flask import Flask
from src.di.container import Container
from src.web.module.game_module import create_game_module

app = Flask(__name__)

# Получаем зависимости из контейнера
repo = Container.repository()
service = Container.service()

# Регистрируем блюпринт
game_bp = create_game_module(repo, service)
app.register_blueprint(game_bp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
