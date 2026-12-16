import unittest
from game_engine import (
    GameEngine, EMPTY, PLAYER_X, PLAYER_O, DRAW,
    coords_to_move, move_to_coords
)


class TestGameEngine(unittest.TestCase):

    def test_coord_conversions(self):
        for r in range(9):
            for c in range(9):
                b, cell = coords_to_move(r, c)
                self.assertEqual(move_to_coords(b, cell), (r, c))

    def test_initial_state(self):
        game = GameEngine()
        self.assertEqual(game.get_allowed_boards(), list(range(9)))
        self.assertEqual(len(game.get_legal_moves()), 81)
        self.assertFalse(game.is_terminal())

    def test_non_adjacent_constraint_corner(self):
        game = GameEngine()
        self.assertTrue(game.apply_move((0, 4)))
        self.assertEqual(game.get_allowed_boards(), [0, 2, 5, 6, 7, 8])
        self.assertFalse(game.apply_move((1, 0)))
        self.assertFalse(game.apply_move((4, 4)))
        self.assertTrue(game.apply_move((8, 0)))

    def test_center_lock_and_fallback(self):
        game = GameEngine()
        game.apply_move((4, 0))
        self.assertEqual(game.get_allowed_boards(), [4])
        game.apply_move((4, 3))
        game.apply_move((4, 1))
        game.apply_move((4, 4))
        game.apply_move((4, 2))  # X castiga centrul

        self.assertEqual(game.get_mini_board_status(4), PLAYER_X)
        self.assertEqual(game.get_allowed_boards(), [0, 1, 2, 3, 5, 6, 7, 8])

    def test_mini_board_draw(self):
        game = GameEngine()
        sequence = [
            (4, 0), (4, 1), (4, 2),
            (4, 4), (4, 3), (4, 5),
            (4, 7), (4, 6), (4, 8),
        ]
        for move in sequence:
            self.assertTrue(game.apply_move(move))

        self.assertEqual(game.get_mini_board_status(4), DRAW)
        self.assertFalse(game.is_terminal())

    def test_macro_game_win(self):
        game = GameEngine()
        game.macro_board[0] = PLAYER_X
        game.macro_board[1] = PLAYER_X
        game.last_board = 2
        game.cells[2 * 9 + 0] = PLAYER_X
        game.cells[2 * 9 + 1] = PLAYER_X

        self.assertTrue(game.apply_move((2, 2)))
        self.assertEqual(game.get_mini_board_status(2), PLAYER_X)
        self.assertEqual(game.winner, PLAYER_X)
        self.assertTrue(game.is_terminal())
        self.assertEqual(game.get_legal_moves(), [])

    def test_clone_isolation(self):
        game = GameEngine()
        game.apply_move((0, 0))
        clone = game.clone()
        clone.apply_move((8, 8))

        self.assertEqual(game.cells[8 * 9 + 8], EMPTY)
        self.assertEqual(clone.cells[8 * 9 + 8], PLAYER_O)

    def test_clone_isolation(self):
        game = GameEngine()
        game.apply_move((0, 0))
        clone = game.clone()
        clone.apply_move((8, 8))

        self.assertEqual(game.cells[8 * 9 + 8], EMPTY)
        self.assertEqual(clone.cells[8 * 9 + 8], PLAYER_O)

    def test_random_full_games(self):
        import random
        for _ in range(50):
            game = GameEngine()
            steps = 0
            while not game.is_terminal():
                moves = game.get_legal_moves()
                self.assertTrue(len(moves) > 0)
                move = random.choice(moves)
                self.assertTrue(game.apply_move(move))
                steps += 1
                self.assertLessEqual(steps, 81)
            self.assertIn(game.winner, (PLAYER_X, PLAYER_O, DRAW))

if __name__ == "__main__":
    unittest.main()