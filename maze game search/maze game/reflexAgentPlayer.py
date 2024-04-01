import pygame
import random
from Maps import Map

map = Map()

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