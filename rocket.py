import pygame

class Rocket:
    def __init__(self, rocketY,groundY,velocity,gravity):
        self.rocketY = rocketY
        self.groundY = groundY
        self.velocity = velocity
        self.gravity = gravity
    def checkcollision(self,rocketY,groundY):
        if (rocketY+500) > groundY:
            return "colliding"
    def gravity(self):
        pass
    def drawrocket(self,screen):

        keys = pygame.key.get_pressed()
        res = self.checkcollision(self.rocketY,self.groundY)
        if res == "colliding":
            self.velocity = 0
        if keys[pygame.K_UP]:
            self.velocity+=1
            self.rocketY-= self.velocity
        elif keys[pygame.K_DOWN]:
            self.rocketY+= 5
        elif res != "colliding":
            self.velocity-=1
            self.rocketY-=self.velocity
        else:
            self.gravity = 0
            self.velocity = 0
        self.checkcollision(self.rocketY,groundY=self.groundY)
        pygame.draw.rect(screen,"gray",((1280//2)-200//2,self.rocketY,200,500))
        return self