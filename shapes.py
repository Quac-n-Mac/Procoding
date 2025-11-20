import pygame
pygame.init()
screen = pygame.display.set_mode((640,360))

playing = True

while playing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            playing = False
    screen.fill("darkgreen")
    
    pygame.display.update()