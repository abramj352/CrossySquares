import pygame
import sys
width, height= 1800, 900
screen=pygame.display.set_mode((width, height))

class Square:
    def __init__(self, size=50, speed=5, color="red", areaX=width, areaY=height, start=(0,0)):
        self.size=size
        self.speed=speed
        self.color=color
        self.areaX=areaX
        self.areaY=areaY
        self.area=pygame.Rect(start[0], start[1], areaX, areaY)
        self.sq=pygame.Rect(start[0], start[1], size, size)
    def draw_area(self, screen):
        pygame.draw.rect(screen, "blue", self.area)
    def update(self):
        pass
    def draw(self):
        pass
    def collision(self, other):
        if self.sq.colliderect(other.sq):
            return True
        else:
            return False

class Player(Square):
    def __init__(self, size=50, speed=5, color="yellow", areaX=width, areaY=height, start=(0,0)):
        self.start=start
        super().__init__(size=size, speed=speed, color=color, areaX=areaX, areaY=areaY, start=start)
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.sq)
    def reset(self):
        self.sq.left=self.start[0]
        self.sq.top=self.start[1]
    def update(self, screen):
        keys=pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.sq.top-=self.speed
        if keys[pygame.K_s]:
            self.sq.bottom+=self.speed
        if keys[pygame.K_d]:
            self.sq.right+=self.speed
        if keys[pygame.K_a]:
            self.sq.left-=self.speed
        area=screen.get_rect()
        if self.sq.top <=area.top:
            self.sq.top =area.top
        if self.sq.bottom >=area.bottom:
            self.sq.bottom =area.bottom
        if self.sq.left <=area.left:
            self.sq.left =area.left
        if self.sq.right >=area.right:
            self.sq.right =area.right

class Enemy(Square):
    def __init__(self, size=50, speed=5, color="red", Ydir=-1, Xdir=1, areaX=width, areaY=height, start=(0,0), movement="dg"):
        super().__init__(size=size, speed=speed, color=color, areaX=areaX, areaY=areaY, start=start)
        self.Ydir = Ydir
        self.Xdir = Xdir
        self.movement = movement
        self.dir="left"
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.sq)
    def update(self):
        if self.movement=="ud":
            if self.sq.top <= self.area.top:
                self.Ydir=1
            if self.sq.bottom >= self.area.bottom:
                self.Ydir=-1
            self.sq.y+=self.speed*self.Ydir
        if self.movement=="lr":
            if self.sq.left <= self.area.left:
                self.Xdir=1
            if self.sq.right >= self.area.right:
                self.Xdir=-1
            self.sq.x+=self.speed*self.Xdir
        if self.movement=="dg":
            if self.sq.top <= self.area.top:
                self.Ydir=1
            if self.sq.bottom >= self.area.bottom:
                self.Ydir=-1
            if self.sq.left <= self.area.left:
                self.Xdir=1
            if self.sq.right >= self.area.right:
                self.Xdir=-1
            self.sq.x+=self.speed*self.Xdir
            self.sq.y+=self.speed*self.Ydir
        if self.movement=="sq":
            if self.sq.left <= self.area.left and self.dir=="left":
                self.dir="down"
            if self.sq.bottom >= self.area.bottom and self.dir=="down":
                self.dir="right"
            if self.sq.right >= self.area.right and self.dir=="right":
                self.dir="up"
            if self.sq.top <= self.area.top and self.dir=="up":
                self.dir="left"
            if self.dir == "left":
                self.sq.left -= self.speed
            if self.dir == "right":
                self.sq.right += self.speed
            if self.dir == "up":
                self.sq.top -= self.speed
            if self.dir == "down":
                self.sq.bottom += self.speed
class Goal(Square):
    def __init__(self, color="green", size=50, pos=(width-50, height//2)):
        self.color=color
        self.size=size
        self.sq=pygame.Rect(pos[0], pos[1], size, size)
        super().__init__(color=color, size=size, start=pos)
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.sq)
    
            
            
            
            
        
       
            
        
    
    
