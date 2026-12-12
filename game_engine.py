# game_engine.py

EMPTY = 0
PLAYER_X = 1
PLAYER_O = 2
DRAW = 3

# Combinatiile castigatoare pe orice tabla 3x3 atat pt mini-tablas cat si pentur tabla mare
WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # linii
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # coloane
    (0, 4, 8), (2, 4, 6),             # diagonale
)


def coords_to_move(row: int, col: int) -> tuple[int, int]:
    #Converteste coordonatele globale din 9x9 in board_idx, cell_idx 
    board_idx = (row // 3) * 3 + (col // 3)
    cell_idx = (row % 3) * 3 + (col % 3)
    return board_idx, cell_idx


def move_to_coords(board_idx: int, cell_idx: int) -> tuple[int, int]:
    #Converteste board_idx, cell_idx in coordonate globale din 9x9.
    row = (board_idx // 3) * 3 + (cell_idx // 3)
    col = (board_idx % 3) * 3 + (cell_idx % 3)
    return row, col


class GameEngine:
    #Cum gestionam starea jocului si setari

    def __init__(self, starting_player: int = PLAYER_X):
        self.reset(starting_player)

    def reset(self, starting_player: int = PLAYER_X) -> None:
        #Reseteaza tabla 9x9 si starea jocului pentru o partida noua
        if starting_player not in (PLAYER_X, PLAYER_O):
            raise ValueError("starting_player trebuie sa fie PLAYER_X (1) sau PLAYER_O (2).")

        self.cells: list[int] = [EMPTY] * 81        # 9 table mici ori 9 celule
        self.macro_board: list[int] = [EMPTY] * 9   # 0 inseamna activa, 1=X, 2=0, 3 e remiza
        self.current_player: int = starting_player
        self.last_board: int | None = None
        self.last_move: tuple[int, int] | None = None
        self.winner: int = EMPTY                    # 0 inseamna in curs, 1=X, 2=0, 3 e remiza

    def get_cell(self, row: int, col: int) -> int:
        #Returneaza valoarea (0, 1, 2) din celula row, col a tablei 9x9
        board_idx, cell_idx = coords_to_move(row, col)
        return self.cells[board_idx * 9 + cell_idx]

    def get_mini_board_status(self, board_idx: int) -> int:
        #Returneaza starea mini-tablei: 0=activa, 1=X, 2=O, 3=remiza.
        return self.macro_board[board_idx]

    def get_board_9x9(self) -> list[list[int]]:
        #Returneaza tabla completa ca matrice 9x9
        return [[self.get_cell(r, c) for c in range(9)] for r in range(9)]