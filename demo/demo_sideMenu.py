from interface.sideMenu import SideMenu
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

        #init the table screen
        self.side_menu = SideMenu(screen=self.side_menu_screen, playerColor=PLAYER_COLOR, computerColor=COMPUTER_COLOR)
        self.user_text = ""


    def start_game(self):
        self.side_menu.draw_menu()
        self.simulation_rect = self.side_menu.get_simulation_input_rect()
        active=False
        font = pygame.font.Font(None, 32)
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    #i need this because otherwise it would take the window coords and not the ones inside the side_menu
                    input_rect_on_screen = self.simulation_rect.move(self.side_menu_rect.topleft)
                    active = input_rect_on_screen.collidepoint(event.pos)

                if event.type == pygame.KEYDOWN and active:
                    if event.key == pygame.K_BACKSPACE:
                        self.user_text = self.user_text[:-1]
                    elif event.key == pygame.K_RETURN:
                        print(f"You entered: {self.side_menu.get_simulation_input_value()}")
                    else:
                        self.user_text += event.unicode


            # Render text
            self.side_menu.draw_simulation_input(self.side_menu_screen, self.user_text, font)

            pygame.display.flip()

def main():
    game = Game()
    game.start_game()


if __name__ == "__main__":
    main()