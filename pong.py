import pygame as pg
pg.init()

import random as r

class Bat():
    x=0
    y=200
    height=50
    thickness=5
    
    def __init__(self,left):
        if left:
            self.x=2.5
        else:
            self.x=797.5
    
    def draw(self):
        pg.draw.rect(screen,(0,0,0),[self.x-self.thickness/2,self.y-self.height/2,self.thickness,self.height])

class Ball():
    x=400
    y=200
    
    vx=3+r.random()*2
    vy=1+r.random()*2
    
    diameter=25
    
    def draw(self):
        pg.draw.ellipse(screen,(0,0,0),[self.x-self.diameter/2,self.y-self.diameter/2,self.diameter,self.diameter])
    
    def move(self):
        self.x+=self.vx
        self.y+=self.vy
    
class Pong():
    batl=Bat(True)
    batr=Bat(False)
    ball=Ball()
    mode="beforestart"
    s1=0
    s2=0
    
    def draw(self):
        screen.fill((255,255,255))
        self.batl.draw()
        self.batr.draw()
        
        if self.s1<10 and self.s2<10:
            self.count(self.s1,self.s2)
        
        self.ball.draw()
        
        for i in range(400):
            if i%4==0:
                pg.draw.line(screen,(0,0,0),(400,i),(400,i+1))
        
        pg.display.flip()
    
    def do(self):
        self.hit()
        self.ball.move()
        self.draw()
    
    def l_up(self):
        if self.batl.y>self.batl.height/2 and self.mode=="game":
            self.batl.y-=2.5
    def l_down(self):
        if self.batl.y<400-self.batl.height/2 and self.mode=="game":
            self.batl.y+=2.5
    def r_up(self):
        if self.batr.y>self.batr.height/2 and self.mode=="game":
            self.batr.y-=2.5
    def r_down(self):
        if self.batr.y<400-self.batr.height/2 and self.mode=="game":
            self.batr.y+=2.5
    
    def hit(self):
        #obere Kanten?
        if self.ball.y<12.5:
            self.ball.vy=abs(self.ball.vy)
        if self.ball.y>400-12.5:
            self.ball.vy=-abs(self.ball.vy)
        
        #seite
        if 800>self.ball.x>800-5-12.5 and self.batr.y+25 > self.ball.y > self.batr.y-25:
            self.ball.vx=-abs(self.ball.vx)
            self.ball.vx*=1.005
        
        if 0<self.ball.x<12.5+5 and self.batl.y+25 > self.ball.y > self.batl.y-25:
            self.ball.vx=abs(self.ball.vx)
            self.ball.vx*=1.005
            
        #überdiegrenzen
        if self.ball.x<-10:
            self.s2+=1
            self.mode="aftergame"
            
        if self.ball.x>810:
            self.s1+=1
            self.mode="aftergame"
            
        
        
        
    def count(self,s1,s2):
        null=[1,1,1,0,1,1,1]
        eins=[0,0,1,0,0,1,0]
        zwei=[1,0,1,1,1,0,1]
        drei=[1,0,1,1,0,1,1]
        vier=[0,1,1,1,0,1,0]
        funf=[1,1,0,1,0,1,1]
        secs=[1,1,0,1,1,1,1]
        sibn=[1,0,1,1,0,1,0]
        acht=[1,1,1,1,1,1,1]
        neun=[1,1,1,1,0,1,1]
        
        nullbisneun=[null,eins,zwei,drei,vier,funf,secs,sibn,acht,neun]
        
        if nullbisneun[s1][0]==1:
            pg.draw.line(screen,(0,0,0),(325,25),(375,25),2)
        if nullbisneun[s1][1]==1:
            pg.draw.line(screen,(0,0,0),(325,25),(325,75),2)
        if nullbisneun[s1][2]==1:
            pg.draw.line(screen,(0,0,0),(375,25),(375,75),2)
        if nullbisneun[s1][3]==1:
            pg.draw.line(screen,(0,0,0),(325,75),(375,75),2)
        if nullbisneun[s1][4]==1:
            pg.draw.line(screen,(0,0,0),(325,75),(325,125),2)
        if nullbisneun[s1][5]==1:
            pg.draw.line(screen,(0,0,0),(375,75),(375,125),2)
        if nullbisneun[s1][6]==1:
            pg.draw.line(screen,(0,0,0),(325,125),(375,125),2)
        
        if nullbisneun[s2][0]==1:
            pg.draw.line(screen,(0,0,0),(425,25),(475,25),2)
        if nullbisneun[s2][1]==1:
            pg.draw.line(screen,(0,0,0),(425,25),(425,75),2)
        if nullbisneun[s2][2]==1:
            pg.draw.line(screen,(0,0,0),(475,25),(475,75),2)
        if nullbisneun[s2][3]==1:
            pg.draw.line(screen,(0,0,0),(425,75),(475,75),2)
        if nullbisneun[s2][4]==1:
            pg.draw.line(screen,(0,0,0),(425,75),(425,125),2)
        if nullbisneun[s2][5]==1:
            pg.draw.line(screen,(0,0,0),(475,75),(475,125),2)
        if nullbisneun[s2][6]==1:
            pg.draw.line(screen,(0,0,0),(425,125),(475,125),2)
        
        
    
screen=pg.display.set_mode((800,400))
pg.display.set_caption("Ping Pong von Pablo")
clock = pg.time.Clock()

game=Pong()

r_up=False
r_down=False
l_up=False
l_down=False

game.draw()

run=True
while run:
    for event in pg.event.get():
        if event.type==pg.QUIT:
            pg.quit()
            run=False
        if event.type==pg.KEYDOWN:
            if event.key==pg.K_UP:
                r_up=True
            if event.key==pg.K_DOWN:
                r_down=True
            if event.key==pg.K_w:
                l_up=True
            if event.key==pg.K_s:
                l_down=True
            if event.key==pg.K_RETURN:
                if game.mode=="beforestart":
                    game.mode="game"
                if game.mode=="aftergame":
                    game.mode="beforestart"
                    game.ball=Ball()
                    game.draw()
            
            if event.key==pg.K_ESCAPE:
                run=False
        if event.type==pg.KEYUP:
            if event.key==pg.K_UP:
                r_up=False
            if event.key==pg.K_DOWN:
                r_down=False
            if event.key==pg.K_w:
                l_up=False
            if event.key==pg.K_s:
                l_down=False
                
    if r_up:
        game.r_up()
    if r_down:
        game.r_down()
    if l_up:
        game.l_up()
    if l_down:
        game.l_down()
    
    clock.tick(100)
    if game.mode=="game":
        game.do()
                
   
   
                
                
                