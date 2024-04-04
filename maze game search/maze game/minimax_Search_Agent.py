import pygame
import random
from player import Player
from opponent import Opponent
from Maps import Map

class MinimaxSearchAgent:
    def __init__(self, depth=5):
        self.depth = depth

    def evaluation_function(player_pos, opponent_pos, goal_pos):
        return None