import random
from math import sqrt
from player import Player
from opponent import Opponent
from Maps import Map

player = Player(map)
opponent = Opponent(map)
map = Map()

class MinimaxSearchAgent:
    def __init__(self, depth=5):
        self.depth = depth

    def evaluation_function(player_pos, opponent_pos, finish_pos):

        opponent_dist = sqrt((finish_pos[0] - opponent_pos[0]) ** 2 + (finish_pos[1] - opponent_pos[1]) ** 2)
        finish_dist = sqrt((finish_pos[0] - player_pos[0]) ** 2 + (finish_pos[1] - player_pos[1]) ** 2)

        score = (1 / (1 + finish_dist)) + (2 * opponent_dist)

        return score
    
    def game_over(pos):
        player_pos = (player.rect.x, player.rect.y)
        finish_pos = map.finish
        
        if player_pos == finish_pos:
            return True
        else:
            return False
    
    def minimax(self, pos, player_pos, opponent_pos, finish_pos, depth, max_turn):
        if depth == 0 or self.game_over(pos):
            return self.evaluation_function(player_pos, opponent_pos, finish_pos)
        
        if max_turn:
            max_value = float('-inf')
            successor_state = self.get_successor(pos)
            for node in successor_state:
                eval = self.minimax(node, depth - 1, False)
                max_value = max(max_value, eval)
            return max_value
        else:
            min_value = float('inf')
            successor_state = self.get_successor(pos)
            for node in successor_state:
                eval = self.minimax(node, depth - 1, True)
                min_value = min(min_value, eval)
            return min_value
        
    def get_successor(self, pos):
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        successors = []
        x, y = pos
        for dx, dy in directions:
            new_pos = (x + dx, y + dy)
            if not map.wall_collision(new_pos[0], new_pos[1]):
                successors.append(new_pos)
        return successors
    
    def best_value():
        return None