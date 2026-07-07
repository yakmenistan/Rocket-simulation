import pygame

class Rocket:
    def __init__(self, rocketY,velocity):
        self.rocketY = rocketY
        self.velocity = velocity
    def checkcollision(self,rocketY,groundY):
        if (rocketY+500) > groundY:
            return True
    def updatepos(self,dt,screen,groundy):
        keys = pygame.key.get_pressed()
        res = self.checkcollision(self.rocketY,groundy)
        if res == True:
            self.velocity = 0
        else:
            self.velocity+=5
            self.rocketY+=self.velocity * dt
        if keys[pygame.K_UP]:
            print("pressed")
            self.velocity-=10
            self.rocketY+=self.velocity * dt
        self.drawrocket(screen)
    def drawrocket(self,screen):
        pygame.draw.rect(screen,"gray",((1280//2)-200//2,self.rocketY,200,500))
        return self