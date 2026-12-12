import math

class MCTS:
    def __init__(self, num_simulations: int = 500, 
                 exploration_const: float = math.sqrt(2)):
        self.num_simulations = num_simulations
        self.exploration_const = exploration_const