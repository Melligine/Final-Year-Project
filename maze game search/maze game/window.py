import pygame
from player import Player
from smallMap import SmallMap

pygame.init()

Pink = (194, 17, 144)
Blue = (0, 166, 255)
player = Player()
smallMap = SmallMap()
Width = 600
Height = 600
Line = 40
screen = pygame.display.set_mode((Width, Height))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(Pink)

    Row = 0
    for line in (smallMap.small_maze): 
        Column = 0
        for char in (line):
            x = Row * (Line)
            y = Column * (Line) 
            if char == '#':
                pygame.draw.rect(screen, Blue, (x, y, Line, Line))
            Column += 1
        Row += 1
    
    key = pygame.key.get_pressed()
    player.update(key)

    screen.blit(player.surf, player.rect)
    
    pygame.display.flip()

pygame.quit()
    