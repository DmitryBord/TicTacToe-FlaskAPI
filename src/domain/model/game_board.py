class GameBoard:
    X = 1
    O = 2

    def __init__(self, size: int = 3):
        self.size = size
        self.matrix = [[0] * size for _ in range(size)]
        # self._winner: int | None = None

    def is_cell_empty(self, x: int, y: int) -> bool:
        return self.matrix[y][x] == 0

    def apply_move(self, x: int, y: int, player_symbol: int) -> None:
        if self.is_cell_empty(x, y):
            self.matrix[y][x] = player_symbol
            # self._winner = None
        else:
            raise ValueError("Cell is already occupied")