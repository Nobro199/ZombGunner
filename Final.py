#default code
import pygame
from player import Player
from shoot import Bullet
from background import BG
from enemy import Zombie,Spawner
from random import randint
pygame.init()
clock=pygame.time.Clock()

#unit settings
TS=64
Wid=TS*12
Len=TS*9
SIZE=(Wid,Len)

#screen and bg
screen=pygame.display.set_mode(SIZE)
bluey=(40,40,120)
bg=pygame.Surface(SIZE)
bg.fill(bluey)

#font setting
font=pygame.font.Font('zomb.ttf', size=100)
#render title on surface
title=font.render('ZOMBUSTER',1,(255,255,255))
titleRect=title.get_rect()
titleRect.center=(Wid/2,Len/2-50)
#make subtitle
sfont=pygame.font.Font('zomb.ttf', size=50)
subtitle=sfont.render('(Click any button so start)',1,(255,255,255))
subtitleRect=subtitle.get_rect()
subtitleRect.center=(Wid/2,Len/2+50)

#load sounds
pygame.mixer.init()
swoosh=pygame.mixer.Sound('mixkit-cartoon-toy-whistle-616.wav')
bonk=pygame.mixer.Sound('bonk.mp3')
coin=pygame.mixer.Sound('coin.wav')
shot=pygame.mixer.Sound('gunshot.mp3')
empty=pygame.mixer.Sound('hit.mp3')
theme=pygame.mixer.Sound('theme.mp3')
#make player and class bullets as sprite group
bullets=pygame.sprite.Group()
player=Player(100,100,bullets)
enemy=Zombie(1000,800,bullets)

#add bg music
theme.play()

############################# INTRO SCREEN LOOP

running=1
while running:
   
    #blit bg and then title
    screen.blit(bg,(0,0))
    screen.blit(title,titleRect)
    screen.blit(subtitle,subtitleRect)
    pygame.display.flip()
    
    #get events
    events=pygame.event.get()
    for e in events:
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.KEYDOWN:
            coin.play()
            running=0
            
            
############################ Difficulty Screen
#normal title settings
bg=pygame.Surface(SIZE)
black=(0,0,0)
bg.fill(black)
font=pygame.font.Font('zomb.ttf',size=70)
title=font.render('Select Difficulty:',1,(255,255,255))
titleRect=title.get_rect(center=(Wid/2,Len/2-120))
sfont=pygame.font.Font('oj.ttf',size=45)
#create options to select difficulty and rect to blit
opt1=sfont.render('1 - Easy',1,(0,255,0))  #change color each selection
opt2=sfont.render('2 - Medium',1,(255,255,0))
opt3=sfont.render('3 - Hard',1,(255,50,50))
opt1Rect=opt1.get_rect(center=(Wid/2,Len/2-20))
opt2Rect=opt2.get_rect(center=(Wid/2,Len/2+40))
opt3Rect=opt3.get_rect(center=(Wid/2,Len/2+100))

running=1
while running:
    #blit it all
    screen.blit(bg,(0,0))
    screen.blit(title,titleRect)
    screen.blit(opt1,opt1Rect)
    screen.blit(opt2,opt2Rect)
    screen.blit(opt3,opt3Rect)
    pygame.display.flip()

    #use number key to select choices
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_1:
                #adjust certain aspects of game
                zspeed=3 #speed
                spawnhp=5 #spawnpoint health
                spawndelay=10000 #delay to spawn zombies
                player.lives=5 #lives
                numspawn=3 #spawner count
                zombs=0 #zombies og spawned
                coin.play()
                running=0
            elif e.key==pygame.K_2:
                zspeed=5
                spawnhp=10
                spawndelay=8000
                player.lives=3
                numspawn=5
                zombs=5
                coin.play()
                running=0
            elif e.key==pygame.K_3:
                zspeed=7
                spawnhp=15
                spawndelay=5000
                player.lives=1
                numspawn=7
                zombs=10
                coin.play()
                running=0         
            
            
################################## INTRO SETTINGS
black=(0,0,0)
bg=pygame.Surface(SIZE)
bg.fill(black)
#font setting
font=pygame.font.Font('oj.ttf', size=80)
#render title on surface
title=font.render('Instructions:',1,(255,255,255))
titleRect=title.get_rect()
titleRect.center=(Wid/2,Len/2-130)
#make subtitle
sfont=pygame.font.Font('oj.ttf', size=40)
subtitle=sfont.render(f'-Shoot the zombies before they touch you.\n-Youll have {player.lives} lives.\n-Use WASD to move.\n-Click cursor to shoot.\n-Destroy all the spawnpoints to win!!',1,(255,255,255))
subtitleRect=subtitle.get_rect()
subtitleRect.center=(Wid/2,Len/2)

############################# Instruction Screen
running=1
while running:
    #blit bg and then title
    screen.blit(bg,(0,0))
    screen.blit(title,titleRect)
    screen.blit(subtitle,subtitleRect)
    pygame.display.flip()
    
    #get events
    events=pygame.event.get()
    for e in events:
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.KEYDOWN:
            coin.play()
            running=0            

#############################
 #create default variables           
walls=pygame.sprite.Group()
level1=BG(1,player,screen,walls)
bg=level1.make_bg()

#default settings
running=1
#font for lives
lifont=pygame.font.Font('oj.ttf', 36)
#for player
x=0
y=0
speedx=4
speedy=4
won=False

#add random zombies and create group
zombies=pygame.sprite.Group()
#all levels get this
zombies.add(Zombie(450,550,bullets,zspeed))
zombies.add(Zombie(200,500,bullets,zspeed))
zombies.add(Zombie(300,300,bullets,zspeed))
zombies.add(Zombie(275,1075,bullets,zspeed))
zombies.add(Zombie(459,740,bullets,zspeed))
zombies.add(Zombie(385,1210,bullets,zspeed))
#spawn more based off of difficullty 
for i in range (zombs):
    zombies.add(Zombie(randint(300,1300),randint(200,650),bullets,zspeed))


#create spawners, set location, and add to group
spawners=pygame.sprite.Group()
spawnpos=[(704,128),(1344,128),(128,576)]
if numspawn==5:
    spawnpos.append((1150,140))
    spawnpos.append((1280,576))
if numspawn==7:
    spawnpos.append((1150,140))
    spawnpos.append((1280,576))
    spawnpos.append((1020,570))
    spawnpos.append((600,600))  
for sx,sy in spawnpos:
    spawners.add(Spawner(sx,sy,spawnhp,spawndelay,zspeed))



#make screen variables to edit
camerax=0
cameray=0
dist=200

mapw=level1.width
maph=level1.height
screenw=screen.get_width()
screenh=screen.get_height()
###################################################### MAIN GAME LOOP
running=1
colli=False
while running:
#blit bg and then player
    clock.tick(60)
    level1.draw
    
    ####basic movement when key pressed
    key=pygame.key.get_pressed()
    
#######X AXIS MOVEMENT AND COLLSISION

    
    #while A or D pressed, move player
    if key[pygame.K_a]:
        player.x -= speedx
        print(player.x)
    if key[pygame.K_d]:
        player.x += speedx
        print(player.x)
    #round rectangle because too many errors with going throuhh walls when aiming
    player.rect.centerx=round(player.x)
    
    #create list of walls(sprites) in contact with player
    contact=pygame.sprite.spritecollide(player,walls,False)
    for sprite in contact:
        #if key held down, be sure to keep player inside domain
        if key[pygame.K_d]:
            player.rect.right=sprite.rect.left
        elif key[pygame.K_a]:
            player.rect.left=sprite.rect.right
        #round rectangle again
        player.x=player.rect.centerx
        
#######Y AXIS MOVEMENT AND COLLSISION

    #while W or S pressed, move player
    if key[pygame.K_w]:
        player.y -= speedy
        print(player.y)
    if key[pygame.K_s]:
        print(player.y)
        player.y += speedy
    #round rectangle because too many errors with going throuhh walls when aiming
    player.rect.centery=round(player.y)
    
    #create list of walls(sprites) in contact with player
    contact=pygame.sprite.spritecollide(player,walls,False)
    for sprite in contact:
        #if key held down, be sure to keep player inside domain
        if key[pygame.K_s]:  
            player.rect.bottom=sprite.rect.top
        elif key[pygame.K_w]:  
            player.rect.top=sprite.rect.bottom
        player.y=player.rect.centery
    

#######CAMERA MOVEMENT

#move screen right or left if player moved
    if player.rect.right-camerax > screenw-dist:
        camerax=player.rect.right-(screenw-dist)
    elif player.rect.left-camerax < dist:
        camerax=player.rect.left-dist
    #move screen up or down
    if player.rect.bottom-cameray > screenh-dist:
        cameray=player.rect.bottom-(screenh-dist)
    elif player.rect.top-cameray < dist:
        cameray=player.rect.top-dist
    #keep camera  from going too far off edge to blackness
    camerax=max(0, min(camerax,mapw-screenw))
    cameray=max(0, min(cameray,maph-screenh))
    
    #check the player and zombies method for mouse movement
    player.checkm(camerax,cameray)
    for zombie in zombies:
        zombie.checkplayer(camerax,cameray,player,walls)
    ########################################make everthing else
        
    #blit bg, player, and zombies and spawners after drawing
    spawners.update(zombies,bullets)
    screen.blit(bg,(-camerax,-cameray))
    player.draw(screen,camerax,cameray)
    #use loop for spawners and zombies since in spritegroup
    for spawner in spawners:
        spawner.draw(screen,camerax,cameray)
   
    for zombie in zombies:
        zombie.draw(screen,camerax,cameray)
        
    #create healthbar for spawners to show health    
    livetext=lifont.render(f"Lives: {player.lives}   Spawners: {len(spawners)}",True,(255,255,255))
    screen.blit(livetext,(20,15))
    #make visuals for ammo too
    ammotext=lifont.render(f"Ammo: {3-int(len(bullets) )}/3",True,(255,255,255))
    ammorect=ammotext.get_rect(topright=(screenw-20,15))
    screen.blit(ammotext,ammorect)    
    
   #edit missile group
    bullets.update(walls,player,zombies)
    
    
    #blit bullets on screen with moving screen
    for bullet in bullets:
        screen.blit(bullet.image,(bullet.rect.x-camerax,bullet.rect.y-cameray))
    
    #if spawners are all gone, win game
    if len(spawners)==0:
        won=True
        running=0

    #finalize flip
    pygame.display.flip()
    
    #get events
    events=pygame.event.get()
    
    #check e types and make elif for each type
    for e in events:
        #keep exit method plusible
        if e.type==pygame.QUIT:
            pygame.quit()
        
        #if mouse clicked then shoot a bullet
        elif e.type==pygame.MOUSEBUTTONDOWN:
            
            #set limit to 3 bullets
            if len(bullets) <3:
                #use player variables inside the bullet class
                bullet = Bullet(player.x,player.y,player.theta)
                #add a new bullet sprite group each time a bullet is created
                bullets.add(bullet)
                shot.play()
            else:
                print('Out of Ammo!!')
                empty.play()
        

        
    #if player collides with zombie then game over    
    if player.colli(zombies):
        bonk.play()
        if player.lives <=0:
            print('Lost')
            running=0
    #get fps
    clock.tick(60)
    fps=clock.get_fps()
    pygame.display.set_caption(f"{fps:0.1f}")

#############################GAME OVER SCREEN
reddy=(230,30,20)
greeny=(0,230,20)
bg.fill(reddy)
#Main text
font=pygame.font.Font('gamer.ttf', size=80)
if won==True:
    title=font.render('CONGRATS YOU WON!!!',1,(255,255,255))
    bg.fill(greeny)
else:
    title=font.render('GAME OVER!!!',1,(255,255,255))
    bg.fill(reddy)
titleRect=title.get_rect()
titleRect.center=(Wid/2,Len/2-50)
#make subtitle
sfont=pygame.font.Font('gamer.ttf', size=40)
subtitle=sfont.render('(Click SPACE button to exit game)',1,(255,255,255))
subtitleRect=subtitle.get_rect()
subtitleRect.center=(Wid/2,Len/2)

running=1
while running:
    #blit bg and then title
    screen.blit(bg,(0,0))
    screen.blit(title,titleRect)
    screen.blit(subtitle,subtitleRect)
    pygame.display.flip()
    
    #get events
    events=pygame.event.get()
    for e in events:
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_SPACE:
                running=0


pygame.quit()
