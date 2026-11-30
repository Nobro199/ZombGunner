import pygame
from math import sin,cos,pi,atan2
from shoot import Bullet
from enemy import Zombie

class Player():
    def __init__(self,x,y,bullets):
        #make player default settings        
        self.x=x
        self.y=y
        self.speedx=0
        self.speedy=0
        self.theta=0
        self.flag=False
        self.image=pygame.Surface((52,43),pygame.SRCALPHA)
        #default for lives and invinsibility timer
        self.lives=5
        self.inv_start=0
        self.inv_ms=3000
        
        
        #blit image on image and face
        self.ss=pygame.image.load('spritesheet_characters.png')
        self.area=(110,132,52,43)
        self.image.blit(self.ss,(0,0),self.area)
        self.rect=self.image.get_rect(center=(x,y))
        self.bullets=bullets
        self.ogimage=self.image
       
        
    
    def draw(self,screen,camerax,cameray):
        #get time
        now=pygame.time.get_ticks()
        
        #blink every 100ms to prove invinsible
        if now<self.inv_start and (now//100)%2 ==0:
            return
        
        #make rotated variable separate for bugs
        rotimage=pygame.transform.rotate(self.ogimage, self.theta)
        #update player position
        drawrect=rotimage.get_rect(center=(self.x,self.y))
        screen.blit(rotimage,(drawrect.x-camerax,drawrect.y-cameray))
        
               
        
        
    def update(self):
    
        #update rectangle
        self.rect.center=(self.x,self.y)
        #round x and y so that doesnt go through wall
        self.rect.centerx=round(self.x)
        self.rect.centery=round(self.y)
        #print corrdinates
        print(self.x)
        print(self.y)

     #check where mouse is
    def checkm(self,camerax,cameray):
            #define self coordinates
            self.x=self.rect.centerx
            self.y=self.rect.centery
            #create mouse coord variables at mouse pos
            mousex,mousey=pygame.mouse.get_pos()
            #ofset coordinates by camera view
            screenx=self.x-camerax
            screeny=self.y-cameray
            #also offset delta
            deltax=mousex-screenx
            deltay=mousey-screeny
            #trig using atan2 to be percise
            phi=atan2(-deltay,deltax)
            self.theta=phi*180/pi
            #more rounding just in case
            self.rect.centerx=round(self.x)
            self.rect.centery=round(self.y)
            
            
    
    def colli(self,zombies):
        #start ticks
        now=pygame.time.get_ticks()
    
        
        #timer does not keep resetting if more zombies collide
        if now<self.inv_start:
            return False
        
        #if player collides with zombie
        if pygame.sprite.spritecollide(self,zombies,False):
            #fart soounds abd minus lives
            fart=pygame.mixer.Sound('fart.wav')
            fart.play()
            self.lives-=1
            #start invinsibility and continuous timer
            self.inv_start=now+self.inv_ms
            return True
        return False

        
    
        
