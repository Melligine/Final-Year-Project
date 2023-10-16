import pygame
pygame.init()

Pink = (194, 17, 144)

screen = pygame.display.set_mode((600, 600))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(Pink)
    pygame.display.flip()

pygame.quit()
    