#Ale
# 12/17/2025
import pygame
import random
pygame.init()
screen = pygame.display.set_mode((1200,800))
pygame.display.set_caption("fruit ninja")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48) #load default font

picture = False

try:
    picture = True
    bg = pygame.image.load("FN_BG.png")
    bg = pygame.transform.scale(bg, (1200, 800))
except:
    picture = False

xpos = 0
ypos = 0
mousePos = (xpos, ypos)
running = True
score = 1

#colors
green = (52, 97, 29)
yellow = (209, 207, 61)
red = (227, 66, 64)
orangeC = (212, 135, 42)
brown = (82, 71, 49)

pattern = []



class Fruit:
    def __init__(self, radius, color, alive):
        self.alive = alive
        self.xpos = random.randrange(60, 1140)
        self.ypos = 900
        self.radius = radius
        if self.xpos < 400:
            self.xv = random.uniform(.1, .9)
        else:
            self.xv = random.uniform(-.9, -1)
        self.yv = -1
        self.speed = 5
        self.color = color
    def draw(self):
        if self.alive == True:
            pygame.draw.circle(screen, (self.color), (self.xpos, self.ypos), self.radius)
    def movement(self):
        self.ypos += self.yv* self.speed
        self.xpos += self.xv
        
        try:
            self.speed -= .02
            10 / self.speed
        except:
            self.yv *= -1
            self.speed += .9
    def collide(self, pos):
         if(pos[0]-self.xpos)**2 + (pos[1]-self.ypos)**2 <=50**2 and self.alive:
             self.alive = False
             global score
             score += 1
             
     
class slash:
    def __init__(self, mousePos):
        self.xpos = mousePos[0]
        self.ypos = mousePos[1]
        self.radius = 10
        self.color = 255
        self.isalive = True
        self.ticker = 0
    def draw(self):
        if self.isalive:
            pygame.draw.circle(screen, (self.color, self.color, self.color), (self.xpos, self.ypos), self.radius)     
    def update(self):
        self.ticker += 1
        
        if self.ticker % 2 == 0 and self.color != 5:
            self.color -= 25
            
            
        if self.ticker > 160:
            self.isalive = False
    def get_pos(self):
        return self.xpos, self.ypos

            
line = []
roundstart = True
Draw = False
wm = False
app = False
coco = True
pine = False
ora = False

# 
watermelon = Fruit(50, green, wm)
watermelon = Fruit(50, green, wm)
apple = Fruit(15, red, app)
coconut = Fruit(25, brown, coco)
pineapple = Fruit(33, yellow, pine)
orange = Fruit(20, orangeC, ora)

pos = ()
            
                

while running:
    clock.tick(120)
    #print(mousePos)
    
    #event queue______________________________________________
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = false
        
        #keyboard input
        elif event.type == pygame.MOUSEMOTION:
            mousePos = event.pos
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            Draw = True
           
            
        elif event.type == pygame.MOUSEBUTTONUP:
            Draw = False
            line.clear()
            
    #update section --------------------------------------------
            
    if Draw == True:
        line.append(slash(mousePos))
        
    for i in range(len(line)):
        line[i].update()
        
#     for i in range(len(line)):
#         pos = line[i].get_pos()
#         blueberry.collide(pos)
#         
#     blueberry.movement()

    for i in range(len(line)):
        pos = line[i].get_pos()
        coconut.collide(pos)
        
    coconut.movement()
    if score % 2 == 0:
        roundstart = True
    else:
        roundstart = False

    if roundstart:
        pattern.append(random.randrange(0, 2))
        pattern.append(random.randrange(0, 2))
        print(pattern)
        for i in range(len(pattern)):
            if pattern[i] == 0: #watermelon
                print("WATERMELON ....")
                wm = True
                watermelon.movement()
                for i in range(len(line)):
                    pos = line[i].get_pos()
                    watermelon.collide(pos)
            if pattern[i] == 1: #apple
                print("APPLE ....")
                app = True
                #apple = Fruit(15, red, app)
                apple.movement()
                for i in range(len(line)):
                    pos = line[i].get_pos()
                    apple.collide(pos)
            
    
    #draw section-----------------------------------------------
    if picture == False:
        screen.fill((69, 60, 42))
    else:
        screen.blit(bg, (0, 0))
        
    score_text = font.render("Score: " + str(score - 1), True, (255, 255, 255))
    screen.blit(score_text, (20, 20))
    
    for i in range(len(line)):
        line[i].draw()
        
    coconut.draw()
                   
    if wm == True:
        watermelon.draw()
    if app == True:
        apple.draw()
    
    pygame.display.flip()
    
pygame.quit()
            
            
            
