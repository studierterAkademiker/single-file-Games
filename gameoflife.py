import pygame as pg
from pygame.constants import K_LEFT
pg.init()

import random as r

screen=pg.display.set_mode((1501,801))

class Game:

    #15,8 || 30,16 || 75,40 || 150,80 || 300,160

    w=75
    h=40

    zufallsgrad=0.5 #so groß ist der Anteil der mit lebenden Zellen gefüllten Felder nachdem man r gedrückt hat

    tikspeed=200 #so viele Millisekunden wird zwischen den automatischen Zügen gewartet

    felder=None
    changes=[]


    def __init__(self):

        self.felder=[[False for i in range(self.w)]for i in range(self.h)]

    def draw(self):
        breite=1500/self.w
        hoehe=800/self.h

        screen.fill((255,255,255))

        for i in range(self.w+1):
            pg.draw.line(screen,(120,120,120),[i*1500/self.w,0],[i*1500/self.w,800])
        for i in range(self.h+1):
            pg.draw.line(screen,(120,120,120),[0,i*800/self.h],[1500,i*800/self.h])
        
        for y in range(len(self.felder)):
            for x in range(len(self.felder[y])):
                if self.felder[y][x]:
                    pg.draw.rect(screen,(0,0,0),[x*1500/self.w+1,y*800/self.h+1,1500/self.w-1,800/self.h-1])
                else:
                    pg.draw.rect(screen,(255,255,255),[x*1500/self.w+1,y*800/self.h+1,1500/self.w-1,800/self.h-1])


        pg.display.flip()

    def load(self):

        for y in range(len(self.felder)):
            for x in range(len(self.felder[y])):
                n=0
                
                if y>0:
                    if self.felder[y-1][x]:
                        n+=1
                
                if y>0 and x<self.w-1:
                    if self.felder[y-1][x+1]:
                        n+=1
                
                if x<self.w-1:
                    if self.felder[y][x+1]:
                        n+=1
                
                if x<self.w-1 and y<self.h-1:
                    if self.felder[y+1][x+1]:
                        n+=1
                
                if y<self.h-1:
                    if self.felder[y+1][x]:
                        n+=1
                
                if y<self.h-1 and x>0:
                    if self.felder[y+1][x-1]:
                        n+=1
                
                if x>0:
                    if self.felder[y][x-1]:
                        n+=1
                
                if x>0 and y>0:
                    if self.felder[y-1][x-1]:
                        n+=1


                if self.felder[y][x]:
                    if n>3 or n<2:
                        self.changes.append([y,x,False])
                else:
                    if n==3:
                        self.changes.append([y,x,True])

        #print(self.changes)        

        for c in self.changes:
            self.felder[c[0]][c[1]]=c[2]
            
            if not c[2]:
                pg.draw.rect(screen,(255,255,255),[c[1]*(1500/self.w)+1,c[0]*(800/self.h)+1,1500/self.w-1,800/self.h-1])
            else:
                pg.draw.rect(screen,(0,0,0),[c[1]*(1500/self.w)+1,c[0]*(800/self.h)+1,1500/self.w-1,800/self.h-1])

        pg.display.flip()



    def menu(self):

        def automatisch():
            run=True
            while run:
                for event in pg.event.get():
                    if event.type==pg.QUIT:
                        pg.quit()
                    if event.type==pg.KEYDOWN:
                        if event.key==pg.K_RIGHT:
                            self.tikspeed/=2
                        else:
                            if event.key==pg.K_LEFT and self.tikspeed<2000:
                                self.tikspeed*=2
                            else:
                                run=False

                self.load()
                #self.draw()
                pg.time.delay(int(self.tikspeed))

        def random():
            for y in range(len(self.felder)):
                for x in range(len(self.felder[y])):
                    ra=r.random()
                    if ra<self.zufallsgrad:
                        self.felder[y][x]=True
                    else:
                        self.felder[y][x]=False

        def angeklickt():
            pos=pg.mouse.get_pos()

            x=0
            y=0
            breite=1500/self.w
            hoehe=800/self.h

            for i in range(self.w):
                if pos[0]>i*breite:
                    x=i
            for i in range(self.h):
                if pos[1]>i*hoehe:
                    y=i

            gewechselt=False
            if self.felder[y][x]:
                self.felder[y][x]=False
                gewechselt=True
            if not self.felder[y][x] and not gewechselt:
                self.felder[y][x]=True
            
            self.draw()

        def leeren():
            for y in range(len(self.felder)):
                for x in range(len(self.felder[y])):
                    self.felder[y][x]=False 

        print("Das ist die Eingabe.")
        print("Klicken Sie auf Felder, um ihren Status zu ändern.")
        e=True
        while e:
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    e=False
                if event.type==pg.KEYDOWN:
                    if event.key==pg.K_ESCAPE:#schließen des Fensters
                        e=False
                    if event.key==pg.K_SPACE or event.key==pg.K_RIGHT:#Simulieren eines Zuges
                        self.load()
                        #self.draw()
                    if event.key==pg.K_0:#Leeren des Feldes
                        leeren()
                        self.draw()
                    if event.key==pg.K_RETURN:#automatisches Ablaufen der Züge
                        automatisch()
                    if event.key==pg.K_r:#Feld auf zufälliger Basis befüllen
                        random()
                        self.draw()
                if event.type==pg.MOUSEBUTTONDOWN:
                    angeklickt()
                    



print()
g=Game()
g.draw()
g.menu()


print("Game of Life wurde beendet.")
print()

