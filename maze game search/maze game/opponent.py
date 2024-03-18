import pygame
from Maps import Map

map = Map()

class Opponent(pygame.sprite.Sprite):
        def __init__(self, map_instance):
            pygame.sprite.Sprite.__init__(self)
            self.map = map_instance
            self.surf = pygame.Surface((15, 15))
            self.surf.fill((255, 0, 0))
            self.rect = self.surf.get_rect()
            self.rect.center = (300, 300)
            self.speed = 1