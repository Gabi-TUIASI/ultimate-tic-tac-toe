import interface.table
import interface.sideMenu
import interface.player
import pygame, sys
from game_engine import GameEngine, PLAYER_O, PLAYER_X, coords_to_move, DRAW
from  monte_carlo import MCTS, MCTSNode
from interface.table import PADDING, SQUARE_DIM


PLAYER_COLOR = pygame.color.Color(255, 255, 0)
COMPUTER_COLOR = pygame.color.Color(0, 255, 255)
TABLE_COLOR = pygame.color.Color(255, 0, 0)


class Game:
    def __init__(self):
        pygame.init()
        self.size = width, height = 1280, 920
        self.screen = pygame.display.set_mode(self.size)

        self.game_rect = pygame.Rect(0, 0, 1000, 920)
        self.side_menu_rect = pygame.Rect(1000, 0, 280, 920)

        #rectangles for the game and side menu so I can split them
        self.game_screen = self.screen.subsurface(self.game_rect)
        self.side_menu_screen = self.screen.subsurface(self.side_menu_rect)
        
        #init the player and computer
        self.player = interface.player.Player(PLAYER_COLOR, PLAYER_X)
        self.computer = interface.player.Player(COMPUTER_COLOR, PLAYER_O)

        #init the table screen
        self.game_table = interface.table.GameTable(screen=self.game_screen, tableColor=TABLE_COLOR)
        self.side_menu = interface.sideMenu.SideMenu(screen=self.side_menu_screen, player=self.player, computer=self.computer)

        self.game_engine = GameEngine()
        self.mcts = None
        self.root = None

        self.game_started = False
        self.game_over = False

        self.human_symbol = PLAYER_X
        self.computer_symbol = PLAYER_O


    def initialize_game(self, num_simulations, human_starts):
        if human_starts:
            self.human_symbol = PLAYER_X
            self.computer_symbol = PLAYER_O
            starting_player = PLAYER_X
        else:
            self.human_symbol = PLAYER_O
            self.computer_symbol = PLAYER_X
            starting_player = PLAYER_X

        self.player.symbol = self.human_symbol
        self.computer.symbol = self.computer_symbol

        self.game_engine = GameEngine(starting_player)

        self.mcts = MCTS(
            num_simulations=num_simulations
        )

        self.root = MCTSNode(
            self.game_engine.clone()
        )

        self.game_started = True
        self.game_over = False
        self.side_menu.status = "Your turn" if human_starts else "Computer is thinking..."

    def human_move(self, pos):
        if not self.game_started or self.game_over:
            return

        if self.game_engine.current_player != self.human_symbol:
            return

        x, y = pos

        # Convert window coordinates into board coordinates
        col = (x - PADDING) // SQUARE_DIM
        row = (y - PADDING) // SQUARE_DIM

        if not (0 <= row < 9 and 0 <= col < 9):
            return

        move = coords_to_move(row, col)

        if self.game_engine.apply_move(move, validate=True):

            if self.game_engine.is_terminal():
                self.finish_game()
                return

            # Human moves invalidate the current search tree.
            self.root = MCTSNode(
                self.game_engine.clone()
            )
            self.side_menu.status = "Computer is thinking..."

    def computer_move(self):
        if self.game_engine.is_terminal():
            self.finish_game()
            return

        chosen_node = self.mcts.run(self.root)

        if chosen_node is None:
            return

        self.root = chosen_node

        # Synchronize the actual game state with the selected MCTS state.
        self.game_engine = chosen_node.state.clone()

        if self.game_engine.is_terminal():
            self.finish_game()
        else:
            self.side_menu.status = "Your turn"

    def finish_game(self):
        self.game_over = True

        if self.game_engine.winner == self.human_symbol:
            self.player.add_game

        elif self.game_engine.winner == self.computer_symbol:
            self.computer.add_game

        self.side_menu.status = ("Draw!" if self.game_engine.winner == DRAW
            else "Human won!" if self.game_engine.winner == self.human_symbol
            else "Computer won!")


    def start_new_game(self):
        """Reads the number of simulations from the menu and starts a new game"""
        try:
            num_simulations = int(self.side_menu.get_simulation_input_value())
            #0 or less would crash the MCTS, because it would have no move to choose from
            if num_simulations <= 0:
                raise ValueError
        except ValueError:
            self.side_menu.status = "Enter a number greater than 0"
        else:
            human_starts = not self.side_menu.computer_selected
            self.initialize_game(num_simulations, human_starts)


    def start_game(self):
        simulation_rect = self.side_menu.get_simulation_input_rect()
        active=False
        font = pygame.font.Font(None, 32)

        while True:
            #clear the old frame, otherwise the pieces from the last game stay on the screen
            self.screen.fill((0, 0, 0))

            #because i need to redraw the game every frame
            self.game_table.draw_table()
            if self.game_started:
                self.game_table.draw_game_state(self.game_engine, self.player, self.computer)
            self.side_menu.draw_menu()
            #render text
            self.side_menu.draw_simulation_input(self.side_menu_screen, self.side_menu.user_text, font)

            pygame.display.flip()

            #the computer moves only after the flip, so the human's move is already visible while it thinks
            if self.game_started and not self.game_over and self.game_engine.current_player == self.computer_symbol:
                self.computer_move()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    #i need this because otherwise it would take the window coords and not the ones inside the side_menu
                    input_rect_on_screen = simulation_rect.move(self.side_menu_rect.topleft)
                    active = input_rect_on_screen.collidepoint(event.pos)


                    #check if the button is clieckd
                    start_rect_on_screen = self.side_menu.start_rect.move(self.side_menu_rect.topleft)
                    if start_rect_on_screen.collidepoint(event.pos):
                        self.start_new_game()

                    #check if the click is inside the table
                    if self.game_started:
                        if self.game_rect.collidepoint(event.pos):
                            self.human_move(event.pos)

                if event.type == pygame.KEYDOWN and active:
                    if event.key == pygame.K_BACKSPACE:
                        self.side_menu.user_text = self.side_menu.user_text[:-1]
                    elif event.key == pygame.K_RETURN:
                        self.start_new_game()
                    else:
                        self.side_menu.user_text += event.unicode

def main():
    game = Game()
    game.start_game()


if __name__ == "__main__":
    main()
