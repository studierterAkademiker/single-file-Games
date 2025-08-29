import pygame as pg
pg.init()

import time

class TicTacToe():
    feld=[
    [0,0,0],
    [0,0,0],
    [0,0,0]
    ]
    
    mode="pvp"
    spieler=1


#selbsterklärend
    def draw(self):
        screen.fill((255,255,255))
        pg.draw.line(screen,(0,0,0),(200,0),(200,600),2)
        pg.draw.line(screen,(0,0,0),(400,0),(400,600),2)
        
        pg.draw.line(screen,(0,0,0),(0,200),(600,200),2)
        pg.draw.line(screen,(0,0,0),(0,400),(600,400),2)
        
        zeile=0
        while zeile<3:
            spalte=0
            while spalte<3:
                if self.feld[zeile][spalte]==1:
                    pg.draw.ellipse(screen,(0,0,0),[spalte*200+10,zeile*200+10,180,180],5)
                if self.feld[zeile][spalte]==2:
                    pg.draw.line(screen,(0,0,0),(spalte*200 +15, zeile*200+10),(spalte*200+185,zeile*200+180),5)
                    pg.draw.line(screen,(0,0,0),(spalte*200 +15, zeile*200+180),(spalte*200+185,zeile*200+10),5)                
                
                spalte+=1
            zeile+=1
        
        pg.display.flip()

#ermittelt wenn geklickt wird, und gibt die Mausposition zurück
    def checkforaction(self):
        action=False
        while not action:
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    pg.quit()
                if event.type==pg.MOUSEBUTTONDOWN:
                    pos=pg.mouse.get_pos()
                    return pos
                    action=True

#Umändern von bspw. [187,102] zu [0,0]
    def convertpos(self,pos):
        newpos=[0,0]
        
        for i in range(3):
            if pos[1]>i*200:
                newpos[1]=i
            if pos[0]>i*200:
                newpos[0]=i
                
        return newpos        

#selbsterklärend
    def changeplayer(self):
        changed=False
        if self.spieler==1:
            self.spieler=2
            changed=True
        if self.spieler==2 and changed==False:
            self.spieler=1

#gibt true oder false zurück
    def valid_move(self,move):

        valid=True
        
        if self.feld[move[1]][move[0]]!=0:
            valid=False
            print("ungültiger Zug!")
            
        return valid

#gibt true oder false zurück
    def end(self,feld):
        end=False

        gefuellt=0
        for i in range(3):
            for j in range(3):
                if feld[i][j]!=0:
                    gefuellt+=1
        
        if gefuellt==9:
            end=True
        
        for i in range(3):

            if feld[0][i]!=0 and feld[0][i]==feld[1][i] and feld[1][i]==feld[2][i]:
                end=True
            if feld[i][0]!=0 and feld[i][0]==feld[i][1] and feld[i][1]==feld[i][2]:
                end=True
            
        if feld[0][0]!=0 and feld[0][0]==feld[1][1] and feld[1][1]==feld[2][2]:
            end=True
        if feld[2][0]!=0 and feld[2][0]==feld[1][1] and feld[1][1]==feld[0][2]:
            end=True

        return end

#gibt je nach Sieg Niederlage oder Unentschieden 1; -1; 0 aus (Sicht der KI)
    def state(self,feld):
        state=0

        for i in range(3):

            if feld[0][i]!=0 and feld[0][i]==feld[1][i] and feld[1][i]==feld[2][i]:
                if feld[0][i]==1:
                    state=-1
                else:
                    state=1

            if feld[i][0]!=0 and feld[i][0]==feld[i][1] and feld[i][1]==feld[i][2]:
                if feld[i][0]==1:
                    state=-1
                else:
                    state=1
                    
            
        if feld[0][0]!=0 and feld[0][0]==feld[1][1] and feld[1][1]==feld[2][2]:
            if feld[0][0]==1:
                state=-1
            else:
                state=1

        if feld[2][0]!=0 and feld[2][0]==feld[1][1] and feld[1][1]==feld[0][2]:
            if feld[2][0]==1:
                state=-1
            else:
                state=1
        
        return state

#ermittelt den Zug des Gegners
    def ai(self):

        def minimax(feld,maximizing_player,depth):
            if self.end(feld):
                return self.state(feld)*(10-depth)
            else:
                if maximizing_player:

                    eval=[]
                    #minimax auf alle Züge anwenden
                    for i in range(3):
                        for j in range(3):

                            if feld[i][j]==0:
                                feld[i][j]=2
                                eval.append([minimax(feld,False,depth+1),j,i])
                                feld[i][j]=0

                    #besten Zug ermitteln
                    max=-1000
                    for i in range(len(eval)):
                        if eval[i][0]>max:
                            max=eval[i][0]
                            pos=i
                    
                    if depth==0:
                        print(eval)                        
                        best=eval[pos]
                        print(best)
                        self.feld[best[2]][best[1]]=2

                    return max
                
                else:
                    eval=[]
                    #minimax auf alle Züge anwenden
                    for i in range(3):
                        for j in range(3):

                            if feld[i][j]==0:
                                feld[i][j]=1
                                eval.append(minimax(feld,True,depth+1))
                                feld[i][j]=0

                    #ungünstigsten Zug ermitteln
                    min=1000
                    for i in range(len(eval)):
                        if eval[i]<min:
                            min=eval[i]
                    
                    return min




        neuesfeld=[
            [0,0,0],
            [0,0,0],
            [0,0,0]
        ]

        for i in range(3):
            for j in range(3):
                neuesfeld[i][j]=self.feld[i][j]

        minimax(neuesfeld,True,0)

#sowas wie die main
    def do(self):

        if self.mode=="single":
            run=True
            while run:
                
                for event in pg.event.get():
                    if event.type==pg.QUIT:
                        run=False
                
                self.draw()
                
                if self.spieler==1:

                    found=False
                    while not found:
                        xypos=self.checkforaction()

                        pos=self.convertpos(xypos)

                        if self.valid_move(pos):
                            self.feld[pos[1]][pos[0]]=self.spieler
                            found=True
                else:
                    self.ai()

                self.changeplayer()

                if self.end(self.feld):

                    self.draw()

                    now=time.time()
                    future=now+2

                    while time.time()<future:
                        i=0

                    run=False

        if self.mode=="pvp":
            run=True
            while run:

                for event in pg.event.get():
                    if event.type==pg.QUIT:
                        run=False
                
                self.draw()

                found=False
                while not found:
                    xypos=self.checkforaction()

                    pos=self.convertpos(xypos)

                    if self.valid_move(pos):
                        self.feld[pos[1]][pos[0]]=self.spieler
                        found=True
                
                self.changeplayer()

                if self.end(self.feld):

                    self.draw()

                    now=time.time()
                    future=now+2

                    while time.time()<future:
                        i=0

                    run=False

#regelt die Sachen am Anfang   
def menu():

    screen.fill((255,255,255))

    pg.draw.rect(screen,(0,0,0),[100,100,400,150],5)
    pg.draw.rect(screen,(0,0,0),[100,350,400,150],5)

    pg.draw.ellipse(screen,(0,0,0),[250,125,100,100])

    pg.draw.ellipse(screen,(0,0,0),[150,375,100,100])  
    pg.draw.line(screen,(0,0,0),[350,375],[450,475],5)  
    pg.draw.line(screen,(0,0,0),[350,475],[450,375],5)  

    pg.display.flip()

    mode=""
    singleorpvp=1

    found=False
    while not found:
        for event in pg.event.get():
            if event.type==pg.QUIT:
                pg.quit()
                exit()
            
            if event.type==pg.MOUSEBUTTONDOWN:
                pos=pg.mouse.get_pos()
                
                if pos[0]>100 and pos[0]<500 and pos[1]>100 and pos[1]<250:
                    mode="single"

                    screen.fill((255,255,255))

                    pg.draw.rect(screen,(0,0,0),[100,100,400,150],5)
                    pg.draw.rect(screen,(0,0,0),[90,90,420,170],2)
                    
                    pg.draw.rect(screen,(0,0,0),[100,400,400,150],5)

                    pg.draw.ellipse(screen,(0,0,0),[250,125,100,100])

                    pg.draw.ellipse(screen,(0,0,0),[150,425,100,100])  
                    pg.draw.line(screen,(0,0,0),[350,425],[450,525],5)  
                    pg.draw.line(screen,(0,0,0),[350,525],[450,425],5)  

                    pg.draw.rect(screen,(0,0,0),[200,285,80,80],5)
                    pg.draw.rect(screen,(0,0,0),[320,285,80,80],5)

                    pg.draw.ellipse(screen,(0,0,0),[210,295,60,60])
                    pg.draw.line(screen,(0,0,0),[330,295],[390,355],5)
                    pg.draw.line(screen,(0,0,0),[390,295],[330,355],5)


                    pg.display.flip()

                    found = False
                    while not found:
                        for event in pg.event.get():
                            if event.type==pg.QUIT:
                                pg.quit()
                            
                            if event.type==pg.MOUSEBUTTONDOWN:
                                pos=pg.mouse.get_pos()

                                if pos[0]>200 and pos[0]<280 and pos[1]>285 and pos[1]<365:

                                    pg.draw.rect(screen,(0,0,0),[190,275,100,100],2)
                                    pg.display.flip()    

                                    now=time.time()
                                    future=now+1

                                    while time.time()<future:
                                        i=0

                                    singleorpvp=1
                                    found=True

                                if pos[0]>320 and pos[0]<400 and pos[1]>285 and pos[1]<365:

                                    pg.draw.rect(screen,(0,0,0),[310,275,100,100],2)
                                    pg.display.flip()    

                                    now=time.time()
                                    future=now+1

                                    while time.time()<future:
                                        i=0

                                    singleorpvp=2
                                    found=True
                        

                if pos[0]>100 and pos[0]<500 and pos[1]>350 and pos[1]<500:
                    
                    pg.draw.rect(screen,(0,0,0),[90,340,420,170],2)
                    pg.display.flip()

                    now=time.time()
                    future=now+1

                    while time.time()<future:
                        i=0

                    mode="pvp"

        
        if mode!="":
            return [mode,singleorpvp]

        

screen=pg.display.set_mode((600,600))


run=True
while run:
    for event in pg.event.get():
        if event.type==pg.QUIT:
            run=False
            pg.quit()
    
    game=TicTacToe()
    
    game.feld=[
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]

    setup=menu()

    game.mode=setup[0]
    game.spieler=setup[1]

    game.do()