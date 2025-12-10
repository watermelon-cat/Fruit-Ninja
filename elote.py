#Ale
# 12/10/2025
import pygame
import random
pygame.init()
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("fruit ninja")
clock = pygame.time.Clock()

xpos = 0
ypos = 0
mousePos = (xpos, ypos)

running = True

p1 = ()
p2 = ()
slash = False


class Fruit:
    def __init__(self):
        self.alive = True
        self.xpos = random.randrange(60, 740)
        self.ypos = 900
        #self.width = 50
        #self.height = 50
        self.radius = 30
        if self.xpos < 400:
            self.xv = random.uniform(.1, .9)
        else:
            self.xv = random.uniform(-.9, -1)
        self.yv = -1
        self.speed = 5
    def draw(self):
        pygame.draw.circle(screen, (0, 0, 255), (self.xpos, self.ypos), self.radius)
    def movement(self):
        self.ypos += self.yv* self.speed
        self.xpos += self.xv
        try:
            self.speed -= .02
            10/ self.speed
        except:
            self.yv *= -1
            self.speed += .6
        
            
            
    
            
grape = Fruit()
            
                

while running:
    clock.tick(60)
    print(mousePos)
    
    #event queue_____________________________
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = false
        
        #keyboard input
        elif event.type == pygame.MOUSEMOTION:
            mousePos = event.pos
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            slash = False
            p1 = mousePos
            
        elif event.type == pygame.MOUSEBUTTONUP:
            p2 = mousePos
            slash = True
            
    grape.movement()
            
    screen.fill((0,0,0))
    #print("p11111 is: ",p1)
    #print("p2 is: ",p2)
    
    
    if slash:
        pygame.draw.line(screen, (255, 255, 255), (p1), (p2), 5)
        
    grape.draw()
    pygame.display.flip()
    
pygame.quit()
            
            
            
    



screen.fill((116, 196, 252))
pygame.display.flip()
pygame.quit()
