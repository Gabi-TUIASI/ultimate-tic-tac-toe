import pygame

class SideMenu:
    """Draws the side menu"""
    def __init__(self, screen: pygame.Surface, player, computer):
        self.screen = screen
        self.player = player
        self.computer = computer
        self.playerColor = player.color
        self.computerColor = computer.color
        self.selectedPlayer = {
            None: ""
        }
        self.player_selected = False
        self.computer_selected = False
        self.simulation_input_selected = False
        self.user_text = ""
        self.status = ""
        self.label_font = pygame.font.SysFont("monospace", 15)
        self.start_rect = pygame.Rect(5, 190, 150, 30)

    def draw_menu(self):
        """Draws the whole side menu"""
        self.draw_players_labels(self.screen, self.playerColor, self.computerColor)
        self.draw_select_starting_player(self.screen)
        self.draw_simulations_label(self.screen)
        self.draw_simulation_input_rect(self.screen)
        self.draw_score(self.screen)
        self.draw_status(self.screen)
        self.draw_start_button(self.screen)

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

        #the screen is cleared every frame, so the outline needs to be redrawn every time
        if self.player_selected:
            self.draw_player_select(screen)
        elif self.computer_selected:
            self.draw_computer_select(screen)


    

    def toggle_draw_player_selection(self, screen):
        """Selects the player and deselects the player"""
        self.draw_player_select(screen)
        self.player_selected = True
        self.draw_computer_deselect(screen)
        self.computer_selected = False

            
    def toggle_draw_computer_selection(self, screen):
        """Selects the computer and deselects the player"""
        self.draw_computer_select(screen)
        self.computer_selected = True
        self.draw_player_deselect(screen)
        self.player_selected = False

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

    @property
    def get_player_selected(self) -> bool:
        """Property which retuns a boolean"""
        return self.player_selected == True

    @property
    def get_computer_selected(self) -> bool:
        """Property which returns a boolean"""
        return self.computer_selected == True



    def draw_simulations_label(self, screen):
        """Draws the label with the text representing the nr of simulations"""
        # player_x, player_y = 5, 50
        # computer_x, computer_y = 100, 50
        x, y = 5, 125
        font = pygame.font.SysFont("monospace", 15)
        label = font.render("Nr. of simulations", 1, pygame.color.Color(255, 255, 255))

        screen.blit(label, (x, y))


    def draw_simulation_input_rect(self, screen):
        """Draws the rectangle input for the number of simulations"""
        x, y = 5, 150
        rect = pygame.Rect(x, y, 150, 25)
        pygame.draw.rect(screen, pygame.color.Color(255,255,255), rect, 1, -1)

    def draw_simulation_input(self, screen, text, font):
        """Clears the input box and redraws it with the current text"""
        #save the user input
        self.user_text = text
        
        rect = self.get_simulation_input_rect()
        pygame.draw.rect(screen, (0, 0, 0), rect)
        pygame.draw.rect(screen, (255, 255, 255), rect, 1)
        text_surface = font.render(text, True, (255, 255, 255))
        screen.blit(text_surface, (rect.x+2, rect.y+2))
        

    def get_simulation_input_rect(self):
        """Returns the rect var and the x,y coords for the number of simulations input rect"""
        x, y = 5, 150
        return pygame.Rect(x, y, 150, 25) #i know these 2 lines are redundant but im lazy... :(

    def get_simulation_input_value(self):
        """Returns the text value inside the simulation input rect"""
        return self.user_text



    def draw_score(self, screen):
        """Draws how many games each one has won"""
        playerScore = self.label_font.render(f"Player: {self.player.games_won}", 1, self.playerColor)
        computerScore = self.label_font.render(f"Computer: {self.computer.games_won}", 1, self.computerColor)

        screen.blit(playerScore, (5, 250))
        screen.blit(computerScore, (5, 275))


    def draw_status(self, screen):
        """Draws the message about what is happening in the game"""
        label = self.label_font.render(self.status, 1, (255, 255, 255))
        screen.blit(label, (5, 325))


    def draw_start_button(self, screen):
        """Draws the button which starts a new game"""
        pygame.draw.rect(screen, (255, 255, 255), self.start_rect, 1)
        label = self.label_font.render("Start", 1, (255, 255, 255))
        screen.blit(label, label.get_rect(center=self.start_rect.center))