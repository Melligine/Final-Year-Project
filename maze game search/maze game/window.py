import pygame
from player import Player
from smallMap import SmallMap
from BFS_search import BFS_Search
from DFS_search import DFS_Search
from pygame.locals import (K_1, K_2, K_3, K_4, K_5, KEYDOWN)

pygame.init()

Pink = (194, 17, 144)
Blue = (0, 166, 255)
player = Player()
smallMap = SmallMap()
smallMap.start_point()
Width = 600
Height = 600
Line = 40
screen = pygame.display.set_mode((Width, Height))
maze = smallMap.small_maze
BFS_search = BFS_Search()
DFS_search = DFS_Search()

running = True
bfs_search = False
dfs_search = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == KEYDOWN:
            if event.key == K_1:
                bfs_search = True
                if bfs_search:
                    smallMap.start_point()
                    BFS_search.start = smallMap.start
                    BFS_search.finish = smallMap.finish
                    BFS_search.bfs_Search()
                    bfs_search = False
            if event.key == K_2:
                bfs_search = True
                if dfs_search:
                    smallMap.start_point()
                    DFS_search.start = smallMap.start
                    DFS_search.finish = smallMap.finish
                    DFS_search.dfs_Search()
                    dfs_search = False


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

    if bfs_search:
        BFS_search.bfs_Search()
        player_position = BFS_search.finish
    elif dfs_search:
        DFS_search.dfs_Search()
        player_position = DFS_search.finish
    else:
        player.update(key)
        player_position = player.rect.center

    screen.blit(player.surf, player.rect)
    
    pygame.display.flip()

pygame.quit()
    