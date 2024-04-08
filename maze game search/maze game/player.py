import pygame
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, KEYDOWN, QUIT, K_w, K_a, K_s, K_d)
from Maps import Map

map = Map()

"""
Class which contains the user or agent controlled player which moves around the maze to reach the finish point or avoid opponents.
"""
class Player(pygame.sprite.Sprite):
    """
    Initalizes the player with the map instance and sets the colour, size and starting location of it.

    Params: map_instance which is an instance of the map class.
    """
    def __init__(self, map_instance):
        pygame.sprite.Sprite.__init__(self)
        self.map = map_instance
        self.surf = pygame.Surface((15, 15))
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect()
        self.rect.center = (50, 50)

    """
    Updates the player based on the user keyboard inputs and checks for collisions with the map walls and opponents.

    Params: key which is the keys pressed by the user, and opponent which is an instance of the opponent class.
    """
    def update(self, key, opponent):
        map_width, map_height = self.map.map_size()
        pos = self.rect.copy() 

        if key[K_w]:
            self.rect.move_ip(0, -1)
        if key[K_s]:
            self.rect.move_ip(0, 1)
        if key[K_a]:
            self.rect.move_ip(-1, 0)
        if key[K_d]:
            self.rect.move_ip(1, 0)


        if self.rect.top < 0:
             self.rect.top = 0
        if self.rect.bottom > map_height:
             self.rect.bottom = map_height
        if self.rect.left < 0:
                self.rect.left = 0
        if self.rect.right > map_width:
             self.rect.right = map_width

        corner1 = self.map.wall_collision(self.rect.x, self.rect.y)
        corner2 = self.map.wall_collision(self.rect.x + self.rect.width - 1, self.rect.y)
        corner3 = self.map.wall_collision(self.rect.x, self.rect.y + self.rect.height - 1)
        corner4 = self.map.wall_collision(self.rect.x + self.rect.width - 1, self.rect.y + self.rect.height - 1)

        
        if corner1 or corner2 or corner3 or corner4:
            if key[K_w]:
                self.rect.move_ip(0, 1)
            if key[K_s]:
                self.rect.move_ip(0, -1)
            if key[K_a]:
                self.rect.move_ip(1, 0)
            if key[K_d]:
                self.rect.move_ip(-1, 0)

        if corner1 or corner2 or corner3 or corner4:
            self.rect = pos

        if self.rect.colliderect(opponent.rect):
            self.rect = pos

    """
    Updates the players position based on the current map.

    Params: new_map which is the new map that will be used to update the current map.
    """
    def update_map(self, new_map):
        self.map = new_map
        pos_x, pos_y = self.map.start
        self.rect.center = (pos_x + self.map.Line // 2, pos_y + self.map.Line // 2)  