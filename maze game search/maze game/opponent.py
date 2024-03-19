import pygame
from Maps import Map
import random

map = Map()
Line = 30

class Opponent(pygame.sprite.Sprite):
        def __init__(self, map_instance):
            pygame.sprite.Sprite.__init__(self)
            self.map = map_instance
            self.surf = pygame.Surface((15, 15))
            self.surf.fill((0, 0, 0))
            self.rect = self.surf.get_rect()
            self.rect.center = (350, 280)
            self.last_move = pygame.time.get_ticks()
            self.next_move_cooldown = 350

        def update(self, player):
            time = pygame.time.get_ticks()
            if time - self.last_move > self.next_move_cooldown:
                self.last_move = time
                directions = ['up', 'down', 'left', 'right']
                direction = random.choice(directions)
                pos = self.rect.copy() 

                if direction == 'up':
                    self.rect.move_ip(0, -Line)
                if direction == 'down':
                    self.rect.move_ip(0, Line)
                if direction == 'left':
                    self.rect.move_ip(-Line, 0)
                if direction == 'right':
                    self.rect.move_ip(Line, 0)


                if self.rect.top < 0:
                    self.rect.top = 0
                if self.rect.bottom > 600:
                    self.rect.bottom = 600
                if self.rect.left < 0:
                        self.rect.left = 0
                if self.rect.right > 600:
                    self.rect.right = 600

                corner1 = self.map.wall_collision(self.rect.x, self.rect.y)
                corner2 = self.map.wall_collision(self.rect.x + self.rect.width - 1, self.rect.y)
                corner3 = self.map.wall_collision(self.rect.x, self.rect.y + self.rect.height - 1)
                corner4 = self.map.wall_collision(self.rect.x + self.rect.width - 1, self.rect.y + self.rect.height - 1)

                
                if corner1 or corner2 or corner3 or corner4:
                    if direction == 'up':
                        self.rect.move_ip(0, 1)
                    if direction == 'down':
                        self.rect.move_ip(0, -1)
                    if direction == 'left':
                        self.rect.move_ip(1, 0)
                    if direction == 'right':
                        self.rect.move_ip(-1, 0)

                if corner1 or corner2 or corner3 or corner4:
                    self.rect = pos

                if self.rect.colliderect(player.rect):
                    self.rect = pos