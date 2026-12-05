import interface.table
import interface.sideMenu
import pygame, sys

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
        self.game_table = interface.table.GameTable(screen=self.game_screen)
        self.side_menu = interface.sideMenu.SideMenu(screen=self.side_menu_screen)

    def start_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            self.game_table.draw_table()
            self.side_menu.draw_menu()
            pygame.display.flip()

def main():
    game = Game()
    game.start_game()


if __name__ == "__main__":
    main()
