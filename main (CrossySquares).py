import pygame
import sys
import time
from square import Player, Enemy, Goal

pygame.init()

width, height=1800, 900
screen=pygame.display.set_mode((width, height))
pygame.display.set_caption("Crossy Squares")

clock=pygame.time.Clock()

player=Player(start=(0, 450), speed=7)
goal=Goal()

levels={
    1: [
        Enemy(start=(0, 0), movement="lr", areaX=1800, areaY=50, speed=12),
        Enemy(start=(0, 850), movement="lr", areaX=1800, areaY=50, speed=12),
        Enemy(start=(200, 50), movement="ud", areaX=50, areaY=800, speed=5),
        Enemy(start=(450, 200), movement="ud", areaX=50, areaY=600, speed=8),
        Enemy(start=(700, 100), movement="ud", areaX=50, areaY=700, speed=4),
        Enemy(start=(950, 300), movement="ud", areaX=50, areaY=550, speed=7),
        Enemy(start=(1200, 150), movement="ud", areaX=50, areaY=650, speed=6),
        Enemy(start=(1450, 400), movement="ud", areaX=50, areaY=450, speed=9),
        Enemy(start=(150, 200), movement="lr", areaX=1500, areaY=50, speed=6),
        Enemy(start=(300, 450), movement="lr", areaX=1300, areaY=50, speed=4),
        Enemy(start=(500, 700), movement="lr", areaX=1100, areaY=50, speed=8)
    ],
    2: [
        Enemy(start=(0, 0), movement="lr", areaX=1800, areaY=50, speed=12),
        Enemy(start=(0, 850), movement="lr", areaX=1800, areaY=50, speed=12),
        Enemy(start=(200, 100), movement="sq", areaX=150, areaY=150, speed=4),
        Enemy(start=(200, 400), movement="sq", areaX=150, areaY=150, speed=5),
        Enemy(start=(200, 700), movement="sq", areaX=150, areaY=150, speed=6),
        Enemy(start=(550, 100), movement="sq", areaX=150, areaY=150, speed=7),
        Enemy(start=(550, 400), movement="sq", areaX=150, areaY=150, speed=5),
        Enemy(start=(550, 700), movement="sq", areaX=150, areaY=150, speed=4),
        Enemy(start=(900, 100), movement="sq", areaX=150, areaY=150, speed=7),
        Enemy(start=(900, 400), movement="sq", areaX=150, areaY=150, speed=6),
        Enemy(start=(900, 700), movement="sq", areaX=150, areaY=150, speed=5),
        Enemy(start=(1250, 100), movement="sq", areaX=150, areaY=150, speed=4),
        Enemy(start=(1250, 400), movement="sq", areaX=150, areaY=150, speed=6),
        Enemy(start=(1250, 700), movement="sq", areaX=150, areaY=150, speed=7),
        Enemy(start=(100, 150), movement="dg", areaX=250, areaY=250, speed=5),
        Enemy(start=(400, 500), movement="dg", areaX=200, areaY=200, speed=5),
        Enemy(start=(750, 200), movement="dg", areaX=300, areaY=300, speed=6),
        Enemy(start=(1100, 550), movement="dg", areaX=250, areaY=250, speed=7),
        Enemy(start=(1400, 100), movement="dg", areaX=300, areaY=300, speed=4),
        Enemy(start=(300, 650), movement="dg", areaX=150, areaY=150, speed=6),
        Enemy(start=(1500, 500), movement="dg", areaX=200, areaY=200, speed=5)
    ],
    3: [
        Enemy(start=(50, 50), movement="sq", areaX=150, areaY=150),
        Enemy(start=(200, 250), movement="ud", areaX=50, areaY=300),
        Enemy(start=(50, 600), movement="lr", areaX=200, areaY=50),
        Enemy(start=(150, 700), movement="dg", areaX=150, areaY=150),
        Enemy(start=(350, 100), movement="lr", areaX=200, areaY=50),
        Enemy(start=(450, 250), movement="dg", areaX=150, areaY=200),
        Enemy(start=(350, 500), movement="sq", areaX=200, areaY=200),
        Enemy(start=(450, 750), movement="ud", areaX=50, areaY=100),
        Enemy(start=(650, 50), movement="ud", areaX=50, areaY=400),
        Enemy(start=(750, 150), movement="sq", areaX=150, areaY=150),
        Enemy(start=(650, 550), movement="lr", areaX=200, areaY=50),
        Enemy(start=(750, 650), movement="dg", areaX=200, areaY=200),
        Enemy(start=(800, 400), movement="ud", areaX=50, areaY=150),
        Enemy(start=(950, 100), movement="dg", areaX=200, areaY=200),
        Enemy(start=(1050, 350), movement="lr", areaX=150, areaY=50),
        Enemy(start=(950, 500), movement="ud", areaX=50, areaY=300),
        Enemy(start=(1050, 700), movement="sq", areaX=150, areaY=150),
        Enemy(start=(1250, 50), movement="sq", areaX=200, areaY=200),
        Enemy(start=(1350, 300), movement="ud", areaX=50, areaY=200),
        Enemy(start=(1250, 600), movement="dg", areaX=150, areaY=250),
        Enemy(start=(1350, 800), movement="lr", areaX=200, areaY=50),
        Enemy(start=(1550, 150), movement="lr", areaX=200, areaY=50),
        Enemy(start=(1650, 250), movement="sq", areaX=150, areaY=150),
        Enemy(start=(1550, 500), movement="dg", areaX=200, areaY=200),
        Enemy(start=(1650, 750), movement="ud", areaX=50, areaY=100),
        Enemy(start=(557, 0), movement="lr", areaY=60, areaX=300),
        Enemy(start=(343, 843), movement="lr", areaY=60, areaX=800, speed=6),
        Enemy(start=(1017, 426), movement="dg", areaY=124, areaX=150),
        Enemy(start=(1215, 524), movement="ud", areaY=350, areaX=50),
        Enemy(start=(1443, 337), movement="ud", areaY=400, areaX=50),
        
        ]
    }

level=1
 
win=False

drawn=False

while True:
    clock.tick(70)
    screen.fill("black")
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type==pygame.MOUSEBUTTONDOWN:
            if event.button==1:
                mouseX, mouseY = pygame.mouse.get_pos()
                print(mouseX, mouseY)
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_h:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]:
                    if drawn==False:
                        drawn=True
                    else:
                        drawn=False
            if event.key==pygame.K_w:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]:
                    player.sq.bottom=goal.sq.top-30
                    player.sq.right=1800
                
    
    if player.collision(goal):
        if win==False:
            print("level won")
            my_font=pygame.font.SysFont("arial", 70, False, False)
            text_surf=my_font.render(f"Level Won! Next level in 2 seconds.", True, "white")
            text_rect=text_surf.get_rect(center=(900,450))
            screen.blit(text_surf,text_rect)
            pygame.display.flip()
            time.sleep(3)
            if level<3:
                level+=1
            if level==3:
                level=1
            player.reset()
    
    for enemy in levels[level]:
        if drawn:
            enemy.draw_area(screen)
        
        enemy.draw(screen)
        enemy.update()
        if enemy.collision(player):
            player.reset()
            
    player.draw(screen)
    player.update(screen)
    
    goal.draw(screen)
     
    pygame.display.flip()
