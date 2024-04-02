import pygame
import random
from Maps import Map
from opponent import Opponent

map = Map()
opponent = Opponent(map)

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

    def valid_moves(self, opponents):
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        valid_possible_moves = []

        for dx, dy in directions:
            pos_x, pos_y = (self.rect.x + dx, self.rect.y + dy)
            if self.map.wall_collision(pos_x, pos_y):
                continue

            opponent_collision = False
            for opponent in opponents:
                if opponent.rect.colliderect((pos_x, pos_y, 1, 1)):
                    opponent_collision = True
                    break

            if not opponent_collision:
                valid_possible_moves.append((pos_x, pos_y))

        return valid_possible_moves
    
    def reflex_avoid(self, opponents):
        valid_moves = self.valid_moves(opponents)
        unvisited_tiles = []

        for move in valid_moves:
            dx, dy = move[0] - self.rect.x, move[1] - self.rect.y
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