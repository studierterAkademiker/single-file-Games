import pygame as pg
pg.init()

import time

class viergewinnt():
    feld=[[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0]]
    
    mode="pvp"

    spieler=1

    def draw(self):
        screen.fill((0,0,0))
        pg.draw.rect(screen,(0,0,255),[0,100,700,600])

        for zeile in range(6):
            for spalte in range(7):
                if self.feld[zeile][spalte]==0:
                    pg.draw.ellipse(screen,(0,0,0),[spalte*100+5,100+zeile*100+5,90,90])
                if self.feld[zeile][spalte]==1:
                    pg.draw.ellipse(screen,(255,0,0),[spalte*100+5,100+zeile*100+5,90,90])
                if self.feld[zeile][spalte]==2:
                    pg.draw.ellipse(screen,(255,255,0),[spalte*100+5,100+zeile*100+5,90,90])
                

        pg.display.flip()

    #gibt pos=[243,689] zurück
    def checkforactions(self):
        found=False
        while not found:
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    pg.quit()
                if event.type==pg.MOUSEBUTTONDOWN:
                    pos=pg.mouse.get_pos()
                    found=True

        return pos

    #gibt spalte=3 zurück, erfordert pos=[321,564]
    def convertpos(self,pos):
        
        spalte=0

        for i in range(7):
            if pos[0]>i*100:
                spalte=i

        return spalte

    #gibt True oder False zurück, erfordert das Spielfeld und die Spalte des Zugs
    def valid_move(self,feld,spalte):
        if feld[0][spalte]==0:
            return True
        else:
            return False

    #setzt einen Stein in ein Feld und gibt dieses zurück, erfordert die Spalte und den Spieler des Steins
    def set(self,spalte,spieler):

        self.feld=set(self.feld,spalte,spieler)

    #wechselt den Spieler
    def changeplayer(self):
        changed=False
        if self.spieler==1:
            self.spieler=2
            changed=True
        if self.spieler==2 and changed==False:
            self.spieler=1

    #gibt true oder false, erfordert das Spielfeld
    def end(self,feld):
        end=False

        #horizontal
        for zeile in range(6):
            for spalte in range(4):
                vier=[feld[zeile][spalte],feld[zeile][spalte+1],feld[zeile][spalte+2],feld[zeile][spalte+3]]

                if vier.count(1)==4 or vier.count(2)==4:
                    end=True
        
        #vertikal
        for zeile in range(3):
            for spalte in range(7):
                vier=[feld[zeile][spalte],feld[zeile+1][spalte],feld[zeile+2][spalte],feld[zeile+3][spalte]]

                if vier.count(1)==4 or vier.count(2)==4:
                    end=True
        
        #diagonal unten rechts
        for zeile in range(3):
            for spalte in range(4):
                vier=[feld[zeile][spalte],feld[zeile+1][spalte+1],feld[zeile+2][spalte+2],feld[zeile+3][spalte+3]]
                
                if vier.count(1)==4 or vier.count(2)==4:
                    end=True
        
        #diagonal oben rechts
        zeile=3
        while zeile<6:
            spalte=0
            while spalte<4:
                vier=[feld[zeile][spalte],feld[zeile-1][spalte+1],feld[zeile-2][spalte+2],feld[zeile-3][spalte+3]]

                if vier.count(1)==4 or vier.count(2)==4:
                    end=True

                spalte+=1
            zeile+=1



        return end



    #ermittelt einen Wert aus Sicht des Computers
    def state2(self,feld):
        state=0

        pos=[0,0,0,0]
        neg=[0,0,0,0]



        #horizontal
        for zeile in range(6):
            for spalte in range(4):
                vier=[feld[zeile][spalte],feld[zeile][spalte+1],feld[zeile][spalte+2],feld[zeile][spalte+3]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>0:
                        neg[anzahl-1]+=1
                        #print(zeile)


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>0:
                        pos[anzahl-1]+=1
                        #print(zeile)
        
        #vertikal
        for zeile in range(3):
            for spalte in range(7):
                vier=[feld[zeile][spalte],feld[zeile+1][spalte],feld[zeile+2][spalte],feld[zeile+3][spalte]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>0:
                        neg[anzahl-1]+=1


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>0:
                        pos[anzahl-1]+=1
                        #print(zeile)
        
        #diagonal unten rechts
        for zeile in range(3):
            for spalte in range(4):
                vier=[feld[zeile][spalte],feld[zeile+1][spalte+1],feld[zeile+2][spalte+2],feld[zeile+3][spalte+3]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>0:
                        neg[anzahl-1]+=1


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>0:
                        pos[anzahl-1]+=1
                        #print(zeile)

        #diagonal oben rechts
        zeile=3
        while zeile<6:
            spalte=0
            while spalte<4:
                vier=[feld[zeile][spalte],feld[zeile-1][spalte+1],feld[zeile-2][spalte+2],feld[zeile-3][spalte+3]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>0:
                        neg[anzahl-1]+=1


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>0:
                        pos[anzahl-1]+=1

                spalte+=1
            zeile+=1

        

        state=(pos[0]+pos[1]*5+pos[2]*25+pos[3]*1000)-(neg[0]+neg[1]*5+neg[2]*25+neg[3]*1000)     

        return state

    #lässt den Computer ziehen
    def ai(self,maxdepth):
        def minimax(feld,maximizing_player,alpha,beta,depth,maxdepth):
            if self.end(feld) or depth>=maxdepth:
                return self.state(feld)*(12-depth)
            else:
                if maximizing_player:
                    max=-15000
                    pos=0

                    reihenfolge=[3,2,4,0,6,1,5]
                    for i in range(7):


                        if self.valid_move(feld,reihenfolge[i]):
                            feld=set(feld,reihenfolge[i],2)
                            eval=minimax(feld,False,alpha,beta,depth+1,maxdepth)
                            feld=unset(feld,reihenfolge[i])
                            
                            if eval>max:
                                max=eval
                                pos=reihenfolge[i]

                            if eval>alpha:
                                alpha=eval
                            if beta<=alpha:
                                break
                    
                    if depth==0:
                        self.set(pos,2)
                        print("Computer hat auf ",pos," gesetzt")
                        print("erwartete Punktzahl: ",max)

                    return max
                else:
                    min=15000
                    reihenfolge=[3,2,4,0,6,1,5]
                    for i in range(7):

                        if self.valid_move(feld,reihenfolge[i]):
                            feld=set(feld,reihenfolge[i],1)
                            eval=minimax(feld,True,alpha,beta,depth+1,maxdepth)
                            feld=unset(feld,reihenfolge[i])

                            if eval<min:
                                min=eval
                            
                            if eval<beta:
                                beta=eval
                            if beta<=alpha:
                                break

                    return min  

        neuesfeld=[
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0]
            ]
        
        for zeile in range(6):
            for spalte in range(7):
                neuesfeld[zeile][spalte]=self.feld[zeile][spalte]

        for i in range(7):
            if self.feld[0][i]!=0:
                maxdepth+=1

        print("md: ",maxdepth)
        minimax(neuesfeld,True,-20000,20000,0,maxdepth) 


    def state(self,feld):
        state=0

        pos=[0,0,0]
        neg=[0,0,0]



        #horizontal
        for zeile in range(6):
            for spalte in range(4):
                vier=[feld[zeile][spalte],feld[zeile][spalte+1],feld[zeile][spalte+2],feld[zeile][spalte+3]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>1:
                        neg[anzahl-2]+=1
                        #print(zeile)


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>1:
                        pos[anzahl-2]+=1
                        #print(zeile)
        
        #vertikal
        for zeile in range(3):
            for spalte in range(7):
                vier=[feld[zeile][spalte],feld[zeile+1][spalte],feld[zeile+2][spalte],feld[zeile+3][spalte]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>1:
                        neg[anzahl-2]+=1


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>1:
                        pos[anzahl-2]+=1
                        #print(zeile)
        
        #diagonal unten rechts
        for zeile in range(3):
            for spalte in range(4):
                vier=[feld[zeile][spalte],feld[zeile+1][spalte+1],feld[zeile+2][spalte+2],feld[zeile+3][spalte+3]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>1:
                        neg[anzahl-2]+=1


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>1:
                        pos[anzahl-2]+=1
                        #print(zeile)

        #diagonal oben rechts
        zeile=3
        while zeile<6:
            spalte=0
            while spalte<4:
                vier=[feld[zeile][spalte],feld[zeile-1][spalte+1],feld[zeile-2][spalte+2],feld[zeile-3][spalte+3]]

                if vier.__contains__(1) and not vier.__contains__(2):
                    anzahl=vier.count(1)

                    if anzahl>1:
                        neg[anzahl-2]+=1


                if vier.__contains__(2) and not vier.__contains__(1):
                    anzahl=vier.count(2)
                    
                    if anzahl>1:
                        pos[anzahl-2]+=1

                spalte+=1
            zeile+=1

        

        state=(pos[0]+pos[1]*25+pos[2]*1000)-(neg[0]+neg[1]*25+neg[2]*1000)     

        return state

    def player(self):
        run=True
        while run:
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    run=False

            pos=self.checkforactions()
            spalte=self.convertpos(pos)

            if self.valid_move(self.feld,spalte):
                self.set(spalte,1)
                run=False
                game.draw()

    def do(self,mode,strength):
        if mode=="single":
            if strength>0:
                run=True
                while run:
                    self.draw()
                    
                    if self.spieler==1:
                        pos=self.checkforactions()
                        spalte=self.convertpos(pos)

                        if self.valid_move(self.feld,spalte):
                            self.set(spalte,1)
                            self.changeplayer()
                    else:
                        self.ai(strength)
                        self.changeplayer()
                    
                    if self.end(self.feld):
                        self.draw()

                        now=time.time()
                        future=now+2

                        while time.time()<future:
                            i=0

                        run=False


        if mode=="pvp":

            run=True
            while run:
                self.draw()

                if self.spieler==1:
                    pos=self.checkforactions()
                    spalte=self.convertpos(pos)

                    if self.valid_move(self.feld,spalte):
                        self.set(spalte,1)
                        self.changeplayer()
                else:
                    pos=self.checkforactions()
                    spalte=self.convertpos(pos)

                    if self.valid_move(self.feld,spalte):
                        self.set(spalte,2)
                        self.changeplayer()



#gibt ein Feld zurück, benötigt das Feld, die Spalte und den Spieler
def set(feld,spalte,spieler):
    zeile=0
    while zeile<6:
        if feld[zeile][spalte]!=0:
            feld[zeile-1][spalte]=spieler
            break
        zeile+=1

    if feld[5][spalte]==0:
        feld[5][spalte]=spieler

    return feld
#entfernt einen Stein einer bestimmten Spalte und gibt das Feld zurück
def unset(feld,spalte):
    for i in range(6):
        if feld[i][spalte]!=0:
            feld[i][spalte]=0
            break
    return feld

def menu():
    screen.fill((0,0,0))

    pg.draw.rect(screen,(0,0,255),[50,50,600,275],5)

    pg.draw.ellipse(screen,(255,0,0),[160,142.5,90,90])
    pg.draw.ellipse(screen,(255,0,0),[260,142.5,90,90])
    pg.draw.ellipse(screen,(255,0,0),[360,142.5,90,90])
    pg.draw.ellipse(screen,(255,0,0),[460,142.5,90,90])

    pg.draw.rect(screen,(0,0,255),[50,375,600,275],5)

    pg.draw.ellipse(screen,(255,0,0),[160,417.5,90,90])
    pg.draw.ellipse(screen,(255,0,0),[260,417.5,90,90])
    pg.draw.ellipse(screen,(255,0,0),[360,417.5,90,90])
    pg.draw.ellipse(screen,(255,0,0),[460,417.5,90,90])

    pg.draw.ellipse(screen,(255,255,0),[160,517.5,90,90])
    pg.draw.ellipse(screen,(255,255,0),[260,517.5,90,90])
    pg.draw.ellipse(screen,(255,255,0),[360,517.5,90,90])
    pg.draw.ellipse(screen,(255,255,0),[460,517.5,90,90])


    pg.display.flip()

    mode=""
    strength=0

    found=False
    while not found:

        for event in pg.event.get():
            if event.type==pg.QUIT:
                pg.quit()
            if event.type==pg.MOUSEBUTTONDOWN:
                pos=pg.mouse.get_pos()
                
                if 650>pos[0]>50 and 325>pos[1]>50:
                    mode="single"

                    pg.draw.rect(screen,(0,0,255),[50,50,600,275],8)
                    pg.display.flip()

                    now=time.time()
                    future=now+0.8

                    while time.time()<future:
                        i=0



                if 650>pos[0]>50 and 650>pos[1]>375:
                    mode="pvp"

                    pg.draw.rect(screen,(0,0,255),[50,375,600,275],8)
                    pg.display.flip()

                    now=time.time()
                    future=now+0.8

                    while time.time()<future:
                        i=0

        if mode!="":
            found=True    
    
    if mode=="single":

        def draw(x):
            screen.fill((0,0,0))

            #zahlenstrahl
            pg.draw.rect(screen,(255,255,255),[50,300,600,100],5)

            pg.draw.line(screen,(255,255,255),[50+0*600/7,250],[50+0*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+1*600/7,250],[50+1*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+2*600/7,250],[50+2*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+3*600/7,250],[50+3*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+4*600/7,250],[50+4*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+5*600/7,250],[50+5*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+6*600/7,250],[50+6*600/7,450],3)
            pg.draw.line(screen,(255,255,255),[50+7*600/7,250],[50+7*600/7,450],3)

            #pfeil
            pg.draw.line(screen,(255,0,0),[x-15,240],[x+15,240],6)
            pg.draw.line(screen,(255,0,0),[x-15,240],[x-15,270],6)
            pg.draw.line(screen,(255,0,0),[x+15,240],[x+15,270],6)

            pg.draw.line(screen,(255,0,0),[x-15,270],[x,300],6)
            pg.draw.line(screen,(255,0,0),[x+15,270],[x,300],6)

            #fertig button
            pg.draw.rect(screen,(0,0,255),[200,500,300,150],10)

            pg.draw.rect(screen,(0,0,255),[225,525,100,100],5)
            pg.draw.line(screen,(0,0,255),[375,525],[375,625],5)
            pg.draw.line(screen,(0,0,255),[375,575],[475,525],5)
            pg.draw.line(screen,(0,0,255),[375,575],[475,625],5)

            pg.display.flip()


        xpfeil=300
        pfeilaktiv=False

        found=False
        while not found:
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    pg.quit()
                if event.type==pg.MOUSEBUTTONDOWN and not pfeilaktiv:
                    pos=pg.mouse.get_pos()

                    if xpfeil+15>pos[0]>xpfeil-15 and 300>pos[1]>240:
                        pfeilaktiv=True

                    if 500>pos[0]>200 and 650>pos[1]>500:
                        strength=int( (xpfeil-50)/(600/7))

                        pg.draw.rect(screen,(0,0,255),[200,500,300,150],13)
                        pg.display.flip()

                        now=time.time()
                        future=now+0.8

                        while time.time()<future:
                            i=0
                        
                        found=True
                
                if event.type==pg.MOUSEBUTTONUP:
                    pfeilaktiv=False

                    x=0

                    for i in range(8):
                        if xpfeil>(600/7)*i:
                            x=50+(600/7)*i
                    
                    xpfeil=x

                
            
            if pfeilaktiv and 650>pg.mouse.get_pos()[0]>50:
                xpfeil=pg.mouse.get_pos()[0]
            
            draw(xpfeil)
    
    return [mode,strength]


screen=pg.display.set_mode((700,700))

game=viergewinnt()

run=True
while run:

    for event in pg.event.get():
        if event.type==pg.QUIT:
            pg.quit()

    game.feld=[[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0]]
    game.spieler=1
    m=menu()

    game.do(m[0],m[1])