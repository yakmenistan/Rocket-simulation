import pygame

class Rocket:
    def __init__(self, rocketY):
        self.rocketY = rocketY
    def drawrocket(self,screen):
        pygame.draw.rect(screen,"gray",((1280//2)-200//2,self.rocketY,200,500))