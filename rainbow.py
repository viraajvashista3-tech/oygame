import pygame
def main():
    pygame.init()
    screenw,screenh = 500,500
    screen = pygame.display.set_mode((500,500))
    pygame.display.set_caption("Colour change")
    colours = {
        "red":pygame.Color("red"),
        "blue":pygame.Color("blue"),
        "green":pygame.Color("green"),
        "orange":pygame.Color("orange"),
        "white":pygame.Color("white")
    }
    current_colour = colours["white"]
    x,y = 30,30
    spritew,spriteh = 60,60
    clock = pygame.time.Clock()
    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_a]:
            x-=3
        if pressed[pygame.K_d]:
            x+=3
        if pressed[pygame.K_w]:
            y-=3
        if pressed[pygame.K_s]:
            y+=3
        x = min(max(0,x),screenw-spritew)
        y = min(max(0,y),screenh-spriteh)
        if x == 0:
            current_colour = colours["red"]
        elif x == screenw-spritew:
            current_colour = colours["orange"]
        elif y == 0:
            current_colour = colours["blue"]
        elif y == screenw-spritew:
            current_colour = colours["green"]
        else:
            current_colour = colours["white"]    
        screen.fill((1,42,6))
        pygame.draw.rect(screen,current_colour,(x,y,spritew,spriteh))
        pygame.display.flip()
        clock.tick(90)
    pygame.quit()
if __name__ == "__main__":
    main()