import pygame
from ground import Ground
pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
running = True
dt = 0
groundtexture = pygame.image.load("./imgs/metal.png").convert()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")
    ground = Ground(GroundX=1280//2,GroundY=650,GroundHeight=50,GroundWidth=900).draw(screen,groundtexture)

    pygame.display.flip()

    dt = clock.tick(60)/1000

pygame.quit()