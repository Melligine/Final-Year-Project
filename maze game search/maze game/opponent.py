import pygame
from Maps import Map
import random
from A_Star_search import A_Star_Search

map = Map()
A_star_search = A_Star_Search(map)
Line = 30

class Opponent(pygame.sprite.Sprite):
        def __init__(self, map_instance):
            pygame.sprite.Sprite.__init__(self)
            self.map = map_instance
            self.surf = pygame.Surface((15, 15))
            self.surf.fill((0, 0, 0))
            self.rect = self.surf.get_rect()
            self.rect.center = (345, 285)
            self.last_move = pygame.time.get_ticks()
            self.next_move_cooldown = 350

        def update_random(self, player):
            map_width, map_height = self.map.map_size()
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


        def update_target(self, players):
            map_width, map_height = self.map.map_size()
            time = pygame.time.get_ticks()
            if time - self.last_move > self.next_move_cooldown:
                self.last_move = time
                pos = self.rect.copy()

                closest_player = min(players, key=lambda player: (player.rect.x - self.rect.x) ** 2 + (player.rect.y - self.rect.y) ** 2)
                x_dist = closest_player.rect.centerx - self.rect.centerx
                y_dist = closest_player.rect.centery - self.rect.centery

                if abs(x_dist) > abs(y_dist):
                    direction = 'right' if x_dist > 0 else 'left'
                else:
                    direction = 'down' if y_dist > 0 else 'up'

                if direction == 'up':
                    self.rect.move_ip(0, -Line)
                elif direction == 'down':
                    self.rect.move_ip(0, Line)
                elif direction == 'left':
                    self.rect.move_ip(-Line, 0)
                elif direction == 'right':
                    self.rect.move_ip(Line, 0)

                self.rect.top = max(self.rect.top, 0)
                self.rect.bottom = min(self.rect.bottom, map_height)
                self.rect.left = max(self.rect.left, 0)
                self.rect.right = min(self.rect.right, map_width)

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

                for player in players:
                    if self.rect.colliderect(player.rect):
                        self.rect = pos
                        break  