import pygame
import random
from Maps import Map
from opponent import Opponent

map = Map()
opponent = Opponent()

class PlayerReflexAgent(pygame.sprite.Sprite):
    def __init__(self, map_instance):
        pygame.sprite.Sprite.__init__(self)
        self.map = map_instance
        self.surf = pygame.Surface((15, 15))
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect()
        self.rect.center = (50, 50)
        self.visited = set()

    def update(self, opponents):
        self.reflex_avoid(opponents)

    def valid_moves(self):
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        valid_possible_moves = []

        for dx, dy in directions:
            pos_x, pos_y = (self.rect.x + dx, self.rect.y + dy)
            if not map.wall_collision(pos_x, pos_y):
                valid_possible_moves.append(pos_x, pos_y)

        return valid_possible_moves
    
    def reflex_avoid(self, opponents):
        return None