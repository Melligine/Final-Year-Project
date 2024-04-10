import random
from math import sqrt
from player import Player
from opponent import Opponent
from Maps import Map

player = Player(map)
opponent = Opponent(map)
map = Map()

"""
The MinimaxSearchAgent class is used to implement the Minimax agent as well as the alpha-beta pruning and expectimax agents.
"""
class MinimaxSearchAgent:
    """
    Initalizes the MinimaxSearchAgent with the map instance and sets the depth of the search.

    Params: map_instance (Map) which is The map where the game takes place and depth (int) which is the maximum depth of the search.
    """
    def __init__(self, map_instance, depth=5):
        self.depth = depth
        self.map = map_instance
        
    """
    Evaluates and returns a score for a game state based on the distance of the player and opponent from the finish.

    Params: player_pos (tuple) which is the current position of the player and opponent_pos (tuple) which is the current position of the opponent.
            finish_pos (tuple) which is the position of the finish line.

    Returns: float which is the evaluated score of the current game state.
    """
    def evaluation_function(self, player_pos, opponent_pos, finish_pos):
        opponent_dist = sqrt((finish_pos[0] - opponent_pos[0]) ** 2 + (finish_pos[1] - opponent_pos[1]) ** 2)
        finish_dist = sqrt((finish_pos[0] - player_pos[0]) ** 2 + (finish_pos[1] - player_pos[1]) ** 2)
        score = (1 / (1 + finish_dist)) + (2 * opponent_dist)
        return score
    
    """
    Checks if the game is over.

    Params: player_pos (tuple) which is the current position of the player and finish_pos (tuple) which is the position of the finish tile.

    Returns: bool which is true if the game is over otherwise it returns false.
    """
    def game_over(self, player_pos, finish_pos):
        if player_pos == finish_pos:
            return True
        else:
            return False
        
    """
    Gets the successor states of the current player position.
    """    
    def get_successor(self, pos):
        directions = [(0, -30), (0, 30), (-30, 0), (30, 0)]
        successors = []
        x, y = pos
        for dx, dy in directions:
            new_x, new_y = (x + dx, y + dy)
            if not self.map.wall_collision(new_x, new_y) and self.map.tile_cost(new_x, new_y):
                successors.append((new_x, new_y))
        return successors
    
    """
    Implements the Minimax search algorithm.

    Params: player_pos (tuple)which is the current position of the player.
        opponent_pos (tuple) which is the current position of the opponent.
        finish_pos (tuple) which is the position of the finish tile.
        depth (int) which the current depth in the search tree.
        max_turn (bool) which is true if it's the maximizer's turn otherwise its false.

    Returns: tuple which is the best score and the best move for the current player.
    """
    def minimax(self, player_pos, opponent_pos, finish_pos, depth, max_turn):
        if depth == 0 or self.game_over(player_pos, finish_pos):
            return self.evaluation_function(player_pos, opponent_pos, finish_pos), None

        if max_turn:
            max_value = float('-inf')
            best_move = None
            successor_state = self.get_successor(player_pos)
            for node in successor_state:
                score, _ = self.minimax(node, opponent_pos, finish_pos, depth - 1, False)
                if score > max_value:
                    max_value = score
                    best_move = node
            return max_value, best_move
        else:
            min_value = float('inf')
            best_move = None
            successor_state = self.get_successor(opponent_pos)
            for node in successor_state:
                score, _ = self.minimax(player_pos, node, finish_pos, depth - 1, True)
                if score < min_value:
                    min_value = score
                    best_move = node
            return min_value, best_move

    """
    Implements the Minimax search algorithm with alpha-beta pruning.

    Params: player_pos (tuple), opponent_pos (tuple), finish_pos (tuple), depth (int), max_turn (bool), alpha (float), beta (float).

    Returns: tuple which is the best score and the best move for the current player.
    """        
    def alpha_beta_pruning(self, player_pos, opponent_pos, finish_pos, depth, max_turn, alpha, beta):
        if depth == 0 or self.game_over(player_pos, finish_pos):
            return self.evaluation_function(player_pos, opponent_pos, finish_pos), None

        if max_turn:
            max_value = float('-inf')
            best_move = None
            successor_state = self.get_successor(player_pos)
            for node in successor_state:
                score, _ = self.alpha_beta_pruning(node, opponent_pos, finish_pos, depth - 1, False, alpha, beta)
                if score > max_value:
                    max_value = score
                    best_move = node
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return max_value, best_move
        else:
            min_value = float('inf')
            best_move = None
            successor_state = self.get_successor(opponent_pos)
            for node in successor_state:
                score, _ = self.alpha_beta_pruning(player_pos, node, finish_pos, depth - 1, True, alpha, beta)
                if score < min_value:
                    min_value = score
                    best_move = node
                beta = min(beta, score)
                if beta <= alpha:
                    break
            return min_value, best_move
        
    """
    Implements the Expectimax search algorithm.

    Params: player_pos (tuple), opponent_pos (tuple), finish_pos (tuple), depth (int), max_turn (bool).

    Returns: tuple which is the best score and the best move for the current player.
    """        
    def expectimax(self, player_pos, opponent_pos, finish_pos, depth, max_turn):
        if depth == 0 or self.game_over(player_pos, finish_pos):
            return self.evaluation_function(player_pos, opponent_pos, finish_pos), None

        if max_turn:
            max_value = float('-inf')
            best_move = None
            for node in self.get_successor(player_pos):
                score, _ = self.expectimax(node, opponent_pos, finish_pos, depth - 1, False)
                if score > max_value:
                    max_value = score
                    best_move = node
            return max_value, best_move
        else:
            total_value = 0
            best_move = None
            successor_state = self.get_successor(opponent_pos)
            for node in successor_state:
                score, _ = self.expectimax(player_pos, node, finish_pos, depth - 1, True)
                probability = 1 / len(successor_state)
                total_value += score * probability
            return total_value, None