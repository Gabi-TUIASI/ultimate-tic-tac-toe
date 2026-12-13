import math
import random
from game_engine import GameEngine, DRAW

class MCTSNode:
    def __init__(self, state: GameEngine, parent=None, move=None):
        self.state = state
        self.parent = parent
        self.children = []
        self.move = move
        self.simulations = 0
        self.wins = 0.0
        self.untried_moves = state.get_legal_moves()


class MCTS:
    def __init__(self, num_simulations: int = 500, 
                 exploration_const: float = math.sqrt(2)):
        self.num_simulations = num_simulations
        self.exploration_const = exploration_const
        self.root = None

    def run(self, rootNode: MCTSNode):
        self.root = rootNode
        if self.root.state.is_terminal():
            return None
        if not self.root.children:
            return None
        for i in range(self.num_simulations):
            node = self.select(self.root)
            node = self.expand(node)
            value = self.simulate(node)
            self.backpropagation(node, value)
        maxim = -1
        for i in range(len(self.root.children)):
            node = self.root.children[i]
            if node.simulations > maxim:
                maxim = node.simulations
                pos = i
        return self.root.children[pos]

    def UCB1(self, node):
        if node.simulations == 0:
            return float('inf')
        exploitation = (node.wins / node.simulations)
        denominator = math.log(node.parent.simulations)
        nominator = node.simulations
        exploration = self.exploration_const * math.sqrt(denominator / nominator)
        return exploitation + exploration

    def expand(self, node):
        if node.state.is_terminal() or len(node.untried_moves) == 0:
            return node

        move = node.untried_moves[0]
        node.untried_moves.pop(0)
        new_state = node.state.clone()
        new_state.apply_move(move,  False) #false because there is no need for move validation
        new_node = MCTSNode(new_state, parent=node, move=move)
        node.children.append(new_node)
        return new_node

    def select(self, node):
        while True:
            if node.state.is_terminal():
                return node
            if len(node.untried_moves) != 0:
                return node

            maxim = -1
            for i in range(len(node.children)):
                score = self.UCB1(node.children[i])
                if maxim < score:
                    maxim = score
                    pos = i
            node = node.children[pos]

    def simulate(self, node):
        state = node.state.clone()
        initial_player = node.parent.state.current_player #this is the player who made the move to reach this state so it should be rewarded if he wins
        while (not state.is_terminal()):
            moves = state.get_legal_moves()
            pos = random.randint(0, len(moves)-1)
            state.apply_move(moves[pos], False)
        if initial_player == state.winner:
            return 1
        elif state.winner == DRAW:
            return 0.5
        else:
            return 0

    def backpropagation(self, node, value):
        while node.parent != None:
            node.simulations += 1
            node.wins += value
            if value != 0.5:
                value = 1 - value
            node = node.parent
        node.simulations += 1
        node.wins += value
            
