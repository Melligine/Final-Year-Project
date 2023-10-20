import pygame
from player import Player

pygame.init()

Pink = (194, 17, 144)
player = Player()

screen = pygame.display.set_mode((600, 600))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(Pink)
    
    key = pygame.key.get_pressed()
    player.update(key)

    screen.blit(player.surf, player.rect)
    
    pygame.display.flip()

pygame.quit()
    