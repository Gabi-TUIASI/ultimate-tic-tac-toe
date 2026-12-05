import pygame


class Player:
    """Contains the descriptive parts of any player"""
    def __init__(self, color: pygame.color.Color):
        self.color = color
        self.games_won = 0

    @property
    def add_game(self):
        self.games_won += 1