import pygame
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
    
    def minimax():
        return None

    def min_value():
        return None

    def max_value():
        return None
    
    def best_value():
        return None