import pygame
from rocket import Rocket
from ground import Ground
pygame.init()
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()
running = True
dt = 0
groundtexture = pygame.image.load("./imgs/metal.bmp").convert()
Groundy = 650
rocketY = 100
velocity = 0
gravity = 0
while running:
    dt = clock.tick(60)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("#87CEEB")
    ground = Ground(GroundX=1280//2,GroundY=Groundy,GroundHeight=50,GroundWidth=900).draw(screen,groundtexture)
    rocket = Rocket(rocketY,velocity=velocity)
    rocket.updatepos(dt,screen,Groundy)
    rocketY = rocket.rocketY
    velocity = rocket.velocity
    pygame.display.flip()


pygame.quit()