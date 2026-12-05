import pygame

class SideMenu:
    """Draws the side menu"""
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.playerColor = pygame.color.Color(255, 255, 0)
        self.computerColor = pygame.color.Color(0, 255, 255)

    def draw_menu(self):
        """Draws the whole side menu"""
        self.draw_players_labels(self.screen, self.playerColor, self.computerColor)

    def draw_players_labels(self, screen, playerColor, computerColor):
        """Draws the player and computer labels"""
        playerFont = pygame.font.SysFont("monospace", 15)
        playerLabel = playerFont.render("Player", 1, playerColor)
        computerFont = pygame.font.SysFont("monospace", 15)
        computerLabel = computerFont.render("Computer", 1, computerColor)

        screen.blit(playerLabel, (0, 50))
        screen.blit(computerLabel, (100, 50))