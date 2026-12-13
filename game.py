import interface.table
import interface.sideMenu
import interface.player
import pygame, sys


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
        self.player = interface.player.Player(PLAYER_COLOR)
        self.computer = interface.player.Player(COMPUTER_COLOR)

        #init the table screen
        self.game_table = interface.table.GameTable(screen=self.game_screen, tableColor=TABLE_COLOR)
        self.side_menu = interface.sideMenu.SideMenu(screen=self.side_menu_screen, player=self.player, computer=self.computer)


    def start_game(self):


        simulation_rect = self.side_menu.get_simulation_input_rect()
        active=False
        font = pygame.font.Font(None, 32)

        while True:
            #because i need to redraw the game every frame
            self.game_table.draw_table()
            self.side_menu.draw_menu()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    #i need this because otherwise it would take the window coords and not the ones inside the side_menu
                    input_rect_on_screen = simulation_rect.move(self.side_menu_rect.topleft)
                    active = input_rect_on_screen.collidepoint(event.pos)

                if event.type == pygame.KEYDOWN and active:
                    if event.key == pygame.K_BACKSPACE:
                        self.side_menu.user_text = self.side_menu.user_text[:-1]
                    elif event.key == pygame.K_RETURN:
                        print(f"You entered: {self.side_menu.get_simulation_input_value()}")
                    else:
                        self.side_menu.user_text += event.unicode

            #test drawing X and O
            self.game_table.draw_x(self.screen, self.player.color, 0, 2)
            self.game_table.draw_o(self.screen, self.player.color, 1, 1)

            #render text
            self.side_menu.draw_simulation_input(self.side_menu_screen, self.side_menu.user_text, font)
            pygame.display.flip()

def main():
    game = Game()
    game.start_game()


if __name__ == "__main__":
    main()
