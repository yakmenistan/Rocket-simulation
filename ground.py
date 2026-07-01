import pygame

class Ground:
    def __init__(self,GroundY,GroundHeight,GroundWidth,GroundX):
        self.groundY = GroundY
        self.groundHeight = GroundHeight
        self.groundWidth = GroundWidth
        self.groundX = GroundX
    def draw(self,screen,texture):
        rect = pygame.Rect(self.groundX - self.groundWidth//2, self.groundY, self.groundWidth, self.groundHeight)
        texture = pygame.transform.scale(texture,rect.size)
        screen.blit(texture,rect.topleft)