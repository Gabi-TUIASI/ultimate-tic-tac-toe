import pygame

#dimensions table specific
SQUARE_DIM = 90
SMALL_TABLE_DIM = 3*SQUARE_DIM
TABLE_DIM = 3*SMALL_TABLE_DIM

#otherwise the table would be in the corner and its ew
PADDING = 50

class GameTable:
    """Draws all the game interface elements"""
    def __init__(self, screen: pygame.display.set_mode):
        self.screen = screen
        self.square_color = pygame.color.Color(255, 0, 0, 255)
        self.small_table_color = pygame.color.Color(0, 255, 0)



    def draw_table(self):
        """Draws the whole game table"""
        self.draw_squares(square_color=self.square_color,
                          screen=self.screen)
                
        self.draw_small_tables(small_table_color=self.small_table_color,
                               screen=self.screen)



    def draw_squares(self, square_color, screen):
        """Draws all of the individual squares of the table"""
        padding=15
        for i in range(9):
            for j in range(9):
                rect = pygame.Rect(i*SQUARE_DIM+PADDING, j*SQUARE_DIM+PADDING, SQUARE_DIM, SQUARE_DIM)
                pygame.draw.rect(screen, square_color, rect, 2, 1)




    def draw_small_tables(self, small_table_color, screen):
        """Draws the outline of every 3x3 small table"""
       
        for x in range(4):
            moving_coord = x*SMALL_TABLE_DIM+PADDING
            table_dim_with_padding = TABLE_DIM+PADDING
            #draw on Ox lines
            pygame.draw.line(screen, small_table_color, [PADDING, moving_coord], [table_dim_with_padding, moving_coord], 5)

            #draw on Oy
            pygame.draw.line(screen, small_table_color, [moving_coord, PADDING], [moving_coord, table_dim_with_padding], 5)