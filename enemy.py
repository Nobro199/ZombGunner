import pygame
from math import sin,cos,pi,atan2
from random import randint

class Zombie(pygame.sprite.Sprite):
    def __init__(self,x,y,bullets, speed=3): #make modes changing speed and spawner count
        super().__init__()
        #make enemy
        self.x=x
        self.y=y
        self.speed=speed
        self.theta=0
        self.flag=False
        
        
        #blit image on image and face
        self.image=pygame.Surface((52,43),pygame.SRCALPHA)
        self.ss=pygame.image.load('spritesheet_characters.png')
        self.area=(424,0,35,43)
        self.image.blit(self.ss,(0,0),self.area)
        self.rect=self.image.get_rect()
        self.bullets=bullets
        self.ogimage=self.image
        
        #make sure enemy is rounded so no bugs when colliding with walls
        self.rect = self.image.get_rect(center=(round(self.x), round(self.y)))
    
    def draw(self,screen,camerax,cameray):
        
        #keep self.rect fixed so rotating doesnt go into walls
        rotimage=pygame.transform.rotate(self.ogimage,self.theta)
        drawrect=rotimage.get_rect(center=self.rect.center)
        screen.blit(rotimage,(drawrect.x-camerax,drawrect.y-cameray))
        
        
    def update(self):
    
        #update rectangle
        self.rect.center=(round(self.x),round(self.y))
        print(self.x)
        print(self.y)
        
    #check position    
    def checkplayer(self,camerax,cameray,player,walls):
            #create a field to fin player in range
            field=pygame.Rect(0,0,600,600) 
            field.center=(player.x,player.y)
            
            if self.rect.colliderect(field):
                #if zombie in range, chase player
                deltax=player.x-self.x
                deltay=player.y-self.y
                #using atan2 for more percise location
                phi=atan2(-deltay,deltax)
                self.theta=phi*180/pi
                
                #multiply the angle zombie facing by speed
                dx=self.speed*cos(phi)
                dy=-self.speed*sin(phi)
                
                #####X axis movement and wall collision
                #move towards player
                self.x+=dx
                #round self so doesn't bug with walls
                self.rect.centerx=round(self.x)
                #if collide, stop zombie
                for wall in pygame.sprite.spritecollide(self,walls,False):
                    if dx>0:
                        self.rect.right=wall.rect.left
                    elif dx<0:
                        self.rect.left=wall.rect.right
                    self.x=self.rect.centerx

                #####Y axis movement and wall collision
                #same thing in y dir
                self.y+=dy
                self.rect.centery=round(self.y)
                #collision if statement
                for wall in pygame.sprite.spritecollide(self,walls,False):
                    if dy>0:
                        self.rect.bottom=wall.rect.top
                    elif dy<0:
                        self.rect.top=wall.rect.bottom
                    self.y=self.rect.centery
              
              
class Spawner(pygame.sprite.Sprite): #make modes changing speed and spawner count/health and zombie speed
    def __init__(self,x,y,hp,delay,zspeed):
        super().__init__()
        #define called var
        self.x=x
        self.y=y
        self.hp=hp
        self.max_hp=hp
        self.delay=delay
        self.zspeed=zspeed
        #create tick for spawner
        self.last_spawn=pygame.time.get_ticks()
        #create and draw the spawners. Just basic circle shape, loading pic is too much work
        self.image=pygame.Surface((48,48),pygame.SRCALPHA)
        pygame.draw.circle(self.image,(90,0,120),(24,24),24)
        pygame.draw.circle(self.image,(180,0,255),(24,24),14)
        self.rect=self.image.get_rect(center=(x,y))

    def update(self,zombies,bullets,maxzombies=50): #max cap of 50 zombies
        #ticks start immediately to create zombie
        now=pygame.time.get_ticks()
        #once current time is more than the spawner delay AND no more than max zombies, spawn
        if now-self.last_spawn>=self.delay and len(zombies)<maxzombies:
            #add new zombie to group
            zombies.add(Zombie(self.x+randint(-50,50),self.y+randint(-50,50),bullets,self.zspeed))
            #reset timer
            self.last_spawn=now

        #contact list when bullets collide with spawner
        hits=pygame.sprite.spritecollide(self,bullets,True)
        if hits:
            #subtract health by amount of hits
            self.hp-=len(hits)
            #once health 0, kill
            if self.hp<=0:
                self.kill()
                #more farts
                fart=pygame.mixer.Sound('fart.wav')
                fart.play()

    
    def draw(self,screen,camerax,cameray):
        #more offsetting cuz this kept causing problems
        drawx=self.rect.x-camerax
        drawy=self.rect.y-cameray
        screen.blit(self.image,(drawx,drawy))
        #create visual healthbar
        wid=48
        #create another bar that is a fraction of max
        fill=int(wid*(self.hp/self.max_hp))
        #red for all of it
        pygame.draw.rect(screen,(200,0,0),(drawx,drawy-10,wid,6))
        #green for health remaining
        pygame.draw.rect(screen,(0,220,0),(drawx,drawy-10,fill,6)) 
        
        