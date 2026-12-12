from interface.table import GameTable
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

        #init the table screen
        self.game_table = GameTable(screen=self.game_screen, tableColor=TABLE_COLOR)


    def start_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            self.game_table.draw_table()
            self.game_table.draw_x(self.screen, PLAYER_COLOR, 0, 2)
            self.game_table.draw_o(self.screen, PLAYER_COLOR, 0, 1)
            pygame.display.flip()

def main():
    game = Game()
    game.start_game()


if __name__ == "__main__":
    main()
