import pygame
import random
from Maps import Map
from opponent import Opponent

map = Map()
opponent = Opponent(map)

"""
PlayerReflexAgent class contains multiple functions, one of which is to update the position of the PlayerReflexAgent randomly and 
the other function is to update the position of the PlayerReflexAgent. The aim of the PlayerReflexAgent is to avoid the opponents while also trying to
visit all the tiles in the maze.
"""
class PlayerReflexAgent(pygame.sprite.Sprite):
    """
    Initalizes the PlayerReflexAgent with the map instance and sets the colour, size and starting location of it as well as the visited cells 
    so it can keep track of where it has been.

    Params: map_instance which is an instance of the map class.
    """
    def __init__(self, map_instance):
        pygame.sprite.Sprite.__init__(self)
        self.map = map_instance
        self.surf = pygame.Surface((15, 15))
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect()
        self.rect.center = (50, 50)
        self.visited = set()

    """
    Updates the PlayerReflexAgent randomly in order to avoid opponents.

    Params: opponents which is a list of instances of the opponent class in order to avoid them.
    """
    def update(self, opponents):
        self.reflex_avoid(opponents)

    """
    Determines valid moves that the PlayerReflexAgent can make in order to avoid opponents.

    Params: opponents which is a list of instances of the opponent class in order to avoid them.
    """
    def valid_moves(self, opponents):
        directions = [(0, -30), (30, 0), (0, 30), (-30, 0)]
        valid_possible_moves = []

        for dx, dy in directions:
            pos = self.rect.move(dx, dy)
            if self.map.wall_collision(pos.x, pos.y):
                continue

            opponent_collision = False
            for opponent in opponents:
                if opponent.rect.colliderect(pos):
                    opponent_collision = True
                    break

            if not opponent_collision:
                valid_possible_moves.append((dx, dy))

        return valid_possible_moves
    
    """
    Updates the PlayerReflexAgent position randomly throughout the maze while preferring to visit the unvisited cells.

    Params: opponents which is a list of instances of the opponent class in order to avoid them.
    """    
    def reflex_avoid(self, opponents):
        valid_moves = self.valid_moves(opponents)
        unvisited_tiles = []

        for dx, dy in valid_moves:
            new_pos = (self.rect.x + dx, self.rect.y + dy)
            if new_pos not in self.visited:
                unvisited_tiles.append((dx, dy))

        if unvisited_tiles:
            move = random.choice(unvisited_tiles)
        elif valid_moves:
            move = random.choice(valid_moves)
        else:
            return
        
        dx, dy = move
        self.rect.move_ip(dx, dy)
        self.visited.add((self.rect.x, self.rect.y))