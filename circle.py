import pygame
pygame.init()
screen = pygame.display.set_mode((700,500))
screen.fill((255,255,255))
pygame.draw.circle(screen,(242,85,58),(70,80),50)
pygame.draw.circle(screen,(242,85,58),(300,300),50,3)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
