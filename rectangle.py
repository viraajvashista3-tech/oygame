import pygame
pygame.init()
screen = pygame.display.set_mode((700,500))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.rect(screen,(255,140,42),pygame.Rect(500,80,50,90))
    pygame.draw.rect(screen,(255,140,42),pygame.Rect(50,30,40,90),5)
    pygame.display.flip()