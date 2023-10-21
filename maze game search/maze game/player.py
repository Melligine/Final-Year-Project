import pygame
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, KEYDOWN, QUIT, K_w, K_a, K_s, K_d)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.surf = pygame.Surface((75, 25))
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect()
        self.rect.center = (300, 300)

    def update(self, key):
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
        if self.rect.bottom > 600:
             self.rect.bottom = 600
        if self.rect.left < 0:
                self.rect.left = 0
        if self.rect.right > 600:
             self.rect.right = 600


