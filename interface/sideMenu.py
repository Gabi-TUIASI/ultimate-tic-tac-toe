import pygame

class SideMenu:
    """Draws the side menu"""
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.playerColor = pygame.color.Color(255, 255, 0)
        self.computerColor = pygame.color.Color(0, 255, 255)
        self.selectedPlayer = {
            None: ""
        }
        self.player_selected = False
        self.computer_selected = False

    def draw_menu(self):
        """Draws the whole side menu"""
        self.draw_players_labels(self.screen, self.playerColor, self.computerColor)
        self.draw_select_starting_player(self.screen)

    def draw_players_labels(self, screen, playerColor, computerColor):
        """Draws the player and computer labels"""
        player_x, player_y = 5, 50
        computer_x, computer_y = 100, 50
        playerFont = pygame.font.SysFont("monospace", 15)
        playerLabel = playerFont.render("Player", 1, playerColor)
        computerFont = pygame.font.SysFont("monospace", 15)
        computerLabel = computerFont.render("Computer", 1, computerColor)

        screen.blit(playerLabel, (player_x, player_y))
        screen.blit(computerLabel, (computer_x, computer_y))

    def draw_select_starting_player(self, screen):
        """Draw selected player outline"""
        x,y = pygame.mouse.get_pos()

        if x >= 1000 and x <= 1063 and pygame.mouse.get_pressed()[0] and  y >= 48 and y <= 65:
            self.toggle_draw_player_selection(screen)

        if x >= 1095 and pygame.mouse.get_pressed()[0] and x <= 1175 and y >= 48 and y <= 65:
            self.toggle_draw_computer_selection(screen)

    

    def toggle_draw_player_selection(self, screen):
        """Selects the player and deselects the player"""
        self.draw_player_select(screen)
        self.draw_computer_deselect(screen)

            
    def toggle_draw_computer_selection(self, screen):
        """Selects the computer and deselects the player"""
        self.draw_computer_select(screen)
        self.draw_player_deselect(screen)

    def draw_player_select(self, screen):
        """Draws a rectangle around the 'player' label to showcase its selection"""
        selected_rect = pygame.Rect(0, 48, 63, 20)
        pygame.draw.rect(screen, (0,0,255), selected_rect, 2, 1)

    def draw_computer_select(self, screen):
        """Draws a rectangle around the 'computer' label to showcase its selection"""
        selected_rect = pygame.Rect(95, 48, 80, 20)
        pygame.draw.rect(screen, (0,0,255), selected_rect, 2, 1)

    def draw_player_deselect(self, screen):
        """Draws the background color above the 'selection' rectangle for the player"""
        selected_rect = pygame.Rect(0, 48, 63, 20)
        pygame.draw.rect(screen, (0,0,0), selected_rect, 2, 1)

    def draw_computer_deselect(self, screen):
        """Draws the background color above the 'selection' rectangle for the computer"""
        selected_rect = pygame.Rect(95, 48, 80, 20)
        pygame.draw.rect(screen, (0,0,0), selected_rect, 2, 1)
