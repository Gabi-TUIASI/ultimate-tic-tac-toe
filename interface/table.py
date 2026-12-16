import pygame
from game_engine import PLAYER_X, PLAYER_O

#dimensions table specific
SQUARE_DIM = 90
SMALL_TABLE_DIM = 3*SQUARE_DIM
TABLE_DIM = 3*SMALL_TABLE_DIM

#otherwise the table would be in the corner and its ew
PADDING = 50

class GameTable:
    """Draws all the game interface elements"""
    def __init__(self, screen: pygame.Surface, tableColor):
        self.screen = screen
        self.square_color = tableColor
        # self.small_table_color = pygame.color.Color(0, 255, 0)



    def draw_table(self):
        """Draws the whole game table"""
        self.draw_squares(square_color=self.square_color,
                          screen=self.screen)

        # self.draw_small_table(
        #     small_table_color=self.small_table_color,
        #     screen=self.screen,
        #     x=270,
        #     y=0)



    def draw_squares(self, square_color, screen):
        """Draws all of the individual squares of the table"""
        for i in range(9):
            for j in range(9):
                rect = pygame.Rect(i*SQUARE_DIM+PADDING, j*SQUARE_DIM+PADDING, SQUARE_DIM, SQUARE_DIM)
                pygame.draw.rect(screen, square_color, rect, 2, 1)




    def draw_small_table(self, small_table_color, screen, x:int, y:int):
        """Draws the outline of an 3x3 small table based on the top left X and Y coordonates"""
        coordonates = 3*SQUARE_DIM+PADDING
        pygame.draw.lines(
            screen,
            small_table_color,
            1,
            [(x+PADDING,y+PADDING), (x+coordonates, y+PADDING), (x+coordonates, y+coordonates), (x+PADDING,y+coordonates), (x+PADDING,y+PADDING)],
            5
        )

    def draw_x(self, screen, playerColor, x:int, y:int):
        """Draws the X shape inside a specific squared based on the square's X,Y matrix coordonates (top left)"""
        square_x = x*SQUARE_DIM+PADDING
        square_y = y*SQUARE_DIM+PADDING
        # pygame.draw.circle(screen, playerColor, (square_x+75, square_y+75), 3)
        #its the same as draw_o, idk why x and y need to be inverted, but who cares at this point :)))
        pygame.draw.line(screen, playerColor, (square_y+15, square_x+15), (square_y+75, square_x+75), 2)
        pygame.draw.line(screen, playerColor, (square_y+75, square_x+15), (square_y+15, square_x+75), 2)


    def draw_o(self, screen, playerColor, x:int, y:int):
        """Draws the X shape inside a specific squared based on the square's X,Y matrix coordonates (top left)"""
        square_x = x*SQUARE_DIM+PADDING
        square_y = y*SQUARE_DIM+PADDING

        #x and y are swapped because i made some mistake somewhere and they are inverted here :)))
        #so if you want to draw on position 0,1 of the matrix, it will actually draw on 1,0 if x,y are
        #not swapped like this, sry :)
        pygame.draw.circle(screen, playerColor, (square_y+45, square_x+45), 35, 2)


    def draw_game_state(self, game_engine, player, computer):
        """Draws all the X and O shapes currently on the table, each in the color of the one who placed it"""
        for row in range(9):
            for col in range(9):
                cell = game_engine.get_cell(row, col)

                if cell == PLAYER_X:
                    #the color depends on who has the X, the player or the computer
                    color = player.color if player.symbol == PLAYER_X else computer.color
                    self.draw_x(self.screen, color, row, col)

                elif cell == PLAYER_O:
                    color = player.color if player.symbol == PLAYER_O else computer.color
                    self.draw_o(self.screen, color, row, col)

        self.draw_won_tables(game_engine, player, computer)


    def draw_won_tables(self, game_engine, player, computer):
        """Draws the outline of every small table that has been won, in the color of the one who won it"""
        for row in range(3):
            for col in range(3):
                #the small tables are numbered from 0 to 8, left to right and top to bottom
                status = game_engine.get_mini_board_status(row*3+col)

                if status == PLAYER_X or status == PLAYER_O:
                    #same as above, the color depends on who has the symbol, the player or the computer
                    color = player.color if player.symbol == status else computer.color
                    self.draw_small_table(color, self.screen, col*SMALL_TABLE_DIM, row*SMALL_TABLE_DIM)
