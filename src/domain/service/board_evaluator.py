class BoardEvaluator:

    @staticmethod
    def check_winner(board: list[list[int]]) -> int | None:
        size = len(board)

        # Проверка строк
        for row in board:
            if row[0] != 0 and all(cell == row[0] for cell in row):
                return row[0]

        # Проверка столбцов
        for col in range(size):
            if board[0][col] != 0 and all(board[row][col] == board[0][col] for row in range(size)):
                return board[0][col]

        # Главная диагональ
        if board[0][0] != 0 and all(board[i][i] == board[0][0] for i in range(size)):
            return board[0][0]

        # Побочная диагональ
        if board[0][size - 1] != 0 and all(board[i][size - 1 - i] == board[0][size - 1] for i in range(size)):
            return board[0][size - 1]

        return None

    @staticmethod
    def is_draw(board: list[list[int]]) -> bool:
        if BoardEvaluator.check_winner(board) is not None:
            return False
        for row in board:
            if 0 in row:
                return False
        return True
