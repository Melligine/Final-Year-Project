import pygame
from player import Player
from smallMap import SmallMap
from BFS_search import BFS_Search
from pygame.locals import (K_1, K_2, K_3, K_4, K_5, KEYDOWN)

pygame.init()

Pink = (194, 17, 144)
Blue = (0, 166, 255)
player = Player()
smallMap = SmallMap()
Width = 600
Height = 600
Line = 40
screen = pygame.display.set_mode((Width, Height))
maze = smallMap.small_maze
BFS_search = BFS_Search()

running = True
bfs_search = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == KEYDOWN:
            if event.key == K_1:
                bfs_search = True
    screen.fill(Pink)

    Row = 0
    for line in (smallMap.small_maze): 
        Column = 0
        for char in (line):
            x = Row * (Line)
            y = Column * (Line) 
            if char == '#':
                pygame.draw.rect(screen, Blue, (y, x, Line, Line))
            Column += 1
        Row += 1
    
    key = pygame.key.get_pressed()
    player.update(key)

    screen.blit(player.surf, player.rect)
    
    pygame.display.flip()

pygame.quit()
    