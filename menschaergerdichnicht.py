import random as r
import pygame as pg

class menschaergerdichnicht():
    class Spieler():
        sn=0#Spielernummer von 1 bis 4
        figuren=[]#zweidimensionales array [[Bezeichnung,Position],[]]


        def __init__(self,sn):
            self.sn=sn
            self.figuren=[['h',0],['h',1],['h',2],['h',3]]
        
        def positionen_b(self):#gibt nur Positionen auf der Bahn zurück
            pos=[]
            for f in self.figuren:
                if f[0]=='b':
                    pos.append(f[1])
            
            return pos
    
        def bahnleer(self):#gibt an ob der Spieler Figuren auf der Bahn hat
            bl=True
            for f in self.figuren:
                if f[0]=='b':
                    bl=False
                    break

            return bl

        def jemandzuhause(self):#gibt an ob sich eine Figur im Haus befindet
            jzh=False
            
            for f in self.figuren:
                if f[0]=='h':
                    jzh=True
                    break
            
            return jzh

        def dreimalwuerfeln(self):#gibt an, ob der Spieler dreimal würfeln darf
            z=[0,0,0,0]
            dmw=False

            for f in self.figuren:
                if f[0]=='z':
                    z[f[1]]=1
            
            if z==[0,0,0,0] or z==[0,0,0,1] or z==[0,0,1,1] or z==[0,1,1,1]:
                dmw=True
            
            return dmw

        def rauskommen(self):#entfernt eine Figur aus dem Haus des Spielers
            for i in range(4):
                if self.figuren[i][0]=='h':
                    self.figuren[i]=['b',0]
                    break

        def lochfreimachen(self):#muss man das Lochfreimachen ja oder nein
            lfm=False

            for f in self.figuren:
                 if f==['b',0]:
                     lfm=True
            
            return lfm

        def geschlagen(self,pos):
            pass
            
            for i in range(len(self.figuren)):
                if self.figuren[i]==['b',pos]:#der muss jetzt dort verschwinden und ins Haus rein
                    
                    print("Spieler ",self.sn," wurde geschlagen")

                    h=[]

                    for ff in self.figuren:
                        if ff[0]=='h':
                            h.append(ff[1])
                    
                    for j in range(4):
                        if j not in h:
                            self.figuren[i]=['h',j]
                    
                    break
        #pos in ['b',12]
        def blockiert(self,pos):
            for f in self.figuren:
                if f==pos:
                    return True
            
            return False
        
        def alleblockiert(self,w):
            for f in self.figuren:
                if f[0]=='b' and f[1]+w<40:
                    if not self.blockiert(['b',f[1]+w]):
                        return False
                if f[0]=='b' and 44>f[1]+w>40:
                    if not self.blockiert(['z',f[1]+w-40]):
                        return False
                if f[0]=='z' and f[1]+w<4:
                    if not self.blockiert(['z',f[1]+w]):
                        return False

            
            return True


    spieler=[]#array mit 4 Spielern
    s=1 #von 1 bis 4

    def __init__(self):
        for i in range(4):
            self.spieler.append(self.Spieler(i+1))

    def draw(self):
        #Bereiche deklarieren
        bahn=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        haus=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
        ziel=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]

        for i in range(len(self.spieler)):
            for j in range(len(self.spieler[i].figuren)):
                if self.spieler[i].figuren[j][0]=='b':
                    pos=self.spieler[i].figuren[j][1]

                    if pos+i*10<40:
                        pos=pos+i*10
                    else:
                        pos=pos+i*10-40
                    
                    bahn[pos]=i+1
                if self.spieler[i].figuren[j][0]=='h':
                    haus[i][self.spieler[i].figuren[j][1]]=i+1#weirder bug
                if self.spieler[i].figuren[j][0]=='z':
                    ziel[i][self.spieler[i].figuren[j][1]]=i+1
     
        e=800/11
        farbe=[[255,255,255],[0,0,255],[255,255,0],[0,255,0],[255,0,0]]
        
        screen.fill((217,192,34))

        #haus unten links (haus 1)
        pg.draw.ellipse(screen, farbe[haus[0][0]], [0,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[haus[0][1]], [e,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[haus[0][2]], [0,800-e,e,e])
        pg.draw.ellipse(screen, farbe[haus[0][3]], [e,800-e,e,e])

        #haus oben links (haus 2)
        pg.draw.ellipse(screen, farbe[haus[1][0]], [0,0,e,e])
        pg.draw.ellipse(screen, farbe[haus[1][1]], [e,0,e,e])
        pg.draw.ellipse(screen, farbe[haus[1][2]], [0,e,e,e])
        pg.draw.ellipse(screen, farbe[haus[1][3]], [e,e,e,e])

        #haus oben rechts (haus 3)
        pg.draw.ellipse(screen, farbe[haus[2][0]], [800-2*e,0,e,e])
        pg.draw.ellipse(screen, farbe[haus[2][1]], [800-e,0,e,e])
        pg.draw.ellipse(screen, farbe[haus[2][2]], [800-2*e,e,e,e])
        pg.draw.ellipse(screen, farbe[haus[2][3]], [800-e,e,e,e])

        #haus unten rechts (haus 4)
        pg.draw.ellipse(screen, farbe[haus[3][0]], [800-2*e,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[haus[3][1]], [800-e,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[haus[3][2]], [800-2*e,800-e,e,e])
        pg.draw.ellipse(screen, farbe[haus[3][3]], [800-e,800-e,e,e])


        #bahn
        pg.draw.ellipse(screen, farbe[bahn[0]], [4*e,800-e,e,e])
        pg.draw.ellipse(screen, farbe[1], [4*e,800-e,e,e],3)
        pg.draw.ellipse(screen, farbe[bahn[1]], [4*e,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[2]], [4*e,800-3*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[3]], [4*e,800-4*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[4]], [4*e,800-5*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[5]], [3*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[6]], [2*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[7]], [1*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[8]], [0,800-5*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[9]], [0,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[10]], [0,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[2], [0,800-7*e,e,e],3)

        pg.draw.ellipse(screen, farbe[bahn[11]], [e,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[12]], [2*e,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[13]], [3*e,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[14]], [4*e,800-7*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[15]], [4*e,800-8*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[16]], [4*e,800-9*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[17]], [4*e,800-10*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[18]], [4*e,800-11*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[19]], [5*e,800-11*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[20]], [6*e,800-11*e,e,e])
        pg.draw.ellipse(screen, farbe[3], [6*e,800-11*e,e,e],3)

        pg.draw.ellipse(screen, farbe[bahn[21]], [6*e,800-10*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[22]], [6*e,800-9*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[23]], [6*e,800-8*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[24]], [6*e,800-7*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[25]], [7*e,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[26]], [8*e,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[27]], [9*e,800-7*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[28]], [10*e,800-7*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[29]], [10*e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[30]], [10*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[4], [10*e,800-5*e,e,e],3)

        pg.draw.ellipse(screen, farbe[bahn[31]], [9*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[32]], [8*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[33]], [7*e,800-5*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[34]], [6*e,800-5*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[35]], [6*e,800-4*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[36]], [6*e,800-3*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[37]], [6*e,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[bahn[38]], [6*e,800-1*e,e,e])

        pg.draw.ellipse(screen, farbe[bahn[39]], [5*e,800-1*e,e,e])

        #ziel unten (ziel 1)
        #feld
        pg.draw.ellipse(screen, farbe[ziel[0][0]], [5*e,800-2*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[0][1]], [5*e,800-3*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[0][2]], [5*e,800-4*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[0][3]], [5*e,800-5*e,e,e])
        #umrandung
        pg.draw.ellipse(screen, farbe[1], [5*e,800-2*e,e,e],3)
        pg.draw.ellipse(screen, farbe[1], [5*e,800-3*e,e,e],3)
        pg.draw.ellipse(screen, farbe[1], [5*e,800-4*e,e,e],3)
        pg.draw.ellipse(screen, farbe[1], [5*e,800-5*e,e,e],3)

        #ziel links (ziel 2)
        #feld
        pg.draw.ellipse(screen, farbe[ziel[1][0]], [e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[1][1]], [2*e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[1][2]], [3*e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[1][3]], [4*e,800-6*e,e,e])
        #umrandung
        pg.draw.ellipse(screen, farbe[2], [e,800-6*e,e,e],3)
        pg.draw.ellipse(screen, farbe[2], [2*e,800-6*e,e,e],3)
        pg.draw.ellipse(screen, farbe[2], [3*e,800-6*e,e,e],3)
        pg.draw.ellipse(screen, farbe[2], [4*e,800-6*e,e,e],3)


        #ziel oben (ziel 3)
        #feld
        pg.draw.ellipse(screen, farbe[ziel[2][0]], [5*e,800-10*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[2][1]], [5*e,800-9*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[2][2]], [5*e,800-8*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[2][3]], [5*e,800-7*e,e,e])
        #umrandung
        pg.draw.ellipse(screen, farbe[3], [5*e,800-10*e,e,e],3)
        pg.draw.ellipse(screen, farbe[3], [5*e,800-9*e,e,e],3)
        pg.draw.ellipse(screen, farbe[3], [5*e,800-8*e,e,e],3)
        pg.draw.ellipse(screen, farbe[3], [5*e,800-7*e,e,e],3)


        #ziel rechts (ziel 4)
        #feld
        pg.draw.ellipse(screen, farbe[ziel[3][0]], [9*e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[3][1]], [8*e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[3][2]], [7*e,800-6*e,e,e])
        pg.draw.ellipse(screen, farbe[ziel[3][3]], [6*e,800-6*e,e,e])
        #umrandung
        pg.draw.ellipse(screen, farbe[4], [9*e,800-6*e,e,e],3)
        pg.draw.ellipse(screen, farbe[4], [8*e,800-6*e,e,e],3)
        pg.draw.ellipse(screen, farbe[4], [7*e,800-6*e,e,e],3)
        pg.draw.ellipse(screen, farbe[4], [6*e,800-6*e,e,e],3)

        pg.display.flip()



    def main(self):#regelt den Ablauf des Spiels
        self.draw()

        self.draw()

        while not self.end():
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    pg.quit()
                if event.type==pg.KEYDOWN:
                    self.zug()
                    self.draw()
                    self.spielerwechsel()
                


    def spielerwechsel(self):
        if self.s<4:
            self.s+=1
        else:
            self.s=1


    #bringt sowas wie ['b',16]
    def zugauswahl(self):

        print("Bitte wählen Sie die gewünschte Figur aus.")

        e=800/11
        #ein riesen Haufen Zahlen
        bk=[[4,10],[4,9],[4,8],[4,7],[4,6],[3,6],[2,6],[1,6],[0,6],[0,5],[0,4],[1,4],[2,4],[3,4],[4,4],[4,3],[4,2],[4,1],[4,0],[5,0],
                    [6,0],[6,1],[6,2],[6,3],[6,4],[7,4],[8,4],[9,4],[10,4],[10,5],[10,6],[9,6],[8,6],[7,6],[6,6],[6,7],[6,8],[6,9],[6,10],[5,10]]
        hk=[[[0,9],[1,9],[0,10],[1,10]],
            [[0,0],[1,0],[0,1],[1,1]],
            [[9,0],[10,0],[9,1],[10,1]],
            [[9,9],[10,9],[9,10],[10,10]]]
        zk=[[[5,9],[5,8],[5,7],[5,6]],
            [[1,5],[2,5],[3,5],[4,5]],
            [[5,1],[5,2],[5,3],[5,4]],
            [[9,5],[8,5],[7,5],[6,5]]]


        pos=[]
        eingabe=False
        while not eingabe:
            for event in pg.event.get():
                if event.type==pg.QUIT:
                    pg.quit()
                if event.type==pg.MOUSEBUTTONDOWN:
                    pos=pg.mouse.get_pos()
                    eingabe=True
        
        #pos wird auf sowas wie 1.5 oder 4.6 runtergekürzt
        pos=[pos[0]/e,pos[1]/e]
     

        k=[]#hier kommt mal sowas wie 'b',35 rein

        for p in bk:
            if (p[0]< pos[0] <p[0]+1) and (p[1]< pos[1] <p[1]+1):
                    k.append('b')
                    if bk.index(p)-(self.s-1)*10<0:
                        k.append(bk.index(p)-(self.s-1)*10+40)
                    else:
                        k.append(bk.index(p)-(self.s-1)*10)
        
        if len(k)==0:
            for p in hk[self.s-1]:
                if (p[0]< pos[0] <p[0]+1) and (p[1]< pos[1] <p[1]+1):
                    k.append('h')
                    k.append(hk[self.s-1].index(p))
        
        if len(k)==0:
            for p in zk[self.s-1]:
                if (p[0]< pos[0] <p[0]+1) and (p[1]< pos[1] <p[1]+1):
                    k.append('z')
                    k.append(zk[self.s-1].index(p))

        
        if k in self.spieler[self.s-1].figuren:
            return k
        else:
            return None

                

    def zug(self):
        
        #sorgt dafür dass auf n(aus Sicht von self.s) keiner mehr steht
        def schlagen(n):

            s=self.s+1
            while s<=4:
                if n-10>0:
                    n-=10
                    self.spieler[s-1].geschlagen(n)
                else:
                    n=n-10+40
                    self.spieler[s-1].geschlagen(n)
                
                s+=1
            
            s=1
            while s<self.s:
                if n-10>0:
                    n-=10
                    self.spieler[s-1].geschlagen(n)
                else:
                    n=n-10+40
                    self.spieler[s-1].geschlagen(n)
                
                s+=1

        def bahnleer():

            def dreimalwuerfeln():

                for i in range(3):
                    w=r.randint(1,6)

                    if w==6:

                        print("Spieler ",self.s," hat eine 6 gewürfelt.")


                        zuggefunden=False
                        while not zuggefunden:
                            f=self.zugauswahl()
                            if not f==None:
                                if f[0]=='h':
                                    schlagen(0)

                                    i = self.spieler[self.s-1].figuren.index(f)

                                    self.spieler[self.s-1].figuren[i]=['b',0]

                                    zuggefunden=True

                        
                        self.draw()
                        self.zug()
                        break

              
            def nichtdreimalwuerfeln():

                w=r.randint(1,6)

                if w==6:
                    print("Spieler ",self.s," hat eine 6 gewürfelt.")


                    zuggefunden=False
                    while not zuggefunden:
                        f=self.zugauswahl()
                        if not f==None:
                            if f[0]=='h':
                                schlagen(0)

                                i = self.spieler[self.s-1].figuren.index(f)

                                self.spieler[self.s-1].figuren[i]=['b',0]

                                zuggefunden=True

                    
                    self.draw()
                    self.zug()


            if self.spieler[self.s-1].dreimalwuerfeln():
                dreimalwuerfeln()
            else:
                nichtdreimalwuerfeln()
        
        def nichtbahnleer():

            def lochfreimachen():

                schlagen(w)

                zuggefunden=False
                while not zuggefunden:
                    f=self.zugauswahl()
                    if f!=None:
                        if f==['b',0]:
                            for i in range(4):
                                if self.spieler[self.s-1].figuren[i]==f:
                                    self.spieler[self.s-1].figuren[i]=['b',w]
                                    break
                            break
                        else:
                            print("Bitte beachten Sie die Spielregeln.")

                if w==6:
                    self.draw()
                    self.zug()                      


            def nichtlochfreimachen():


                if w==6 and self.spieler[self.s-1].jemandzuhause() and not self.spieler[self.s-1].blockiert(['b',0]):#wenn man eine 6 gewürfelt hat und noch jemand im Haus ist und das Startloch nicht blockiert ist
                    zuggefunden=False
                    while not zuggefunden:
                        f=self.zugauswahl()
                        if f != None:
                            if f[0]=='h':#wenn man eine im Haus stehende Figur ausgewählt hat
                                schlagen(0)
                                self.spieler[self.s-1].rauskommen()#kann man rauskommen
                                break
                            else:
                                print("Bitte beachten Sie die Spielregeln")
                    
                    self.draw()
                    self.zug()
                            



                else:#das hier entspricht einem ganz normalen Zug
                    zuggefunden=False
                    while not zuggefunden:
                        f=self.zugauswahl()

                        if f!=None:
                            if f[0]=='b' and f[1]+w<40:
                                if not self.spieler[self.s-1].blockiert(['b',f[1]+w]):
                                    schlagen(f[1]+w)

                                    i=self.spieler[self.s-1].figuren.index(f)
                                    self.spieler[self.s-1].figuren[i]=['b',f[1]+w]

                                    break
                            else:
                                if f[0]=='z' and f[1]+w<4:
                                    if not self.spieler[self.s-1].blockiert(['z',f[1]+w]):

                                        i=self.spieler[self.s-1].figuren.index(f)
                                        self.spieler[self.s-1].figuren[i]=['z',f[1]+w]
                                        break
                                if f[0]=='b' and f[1]+w<44:
                                    if not self.spieler[self.s-1].blockiert(['z',f[1]+w-40]):

                                        i=self.spieler[self.s-1].figuren.index(f)
                                        self.spieler[self.s-1].figuren[i]=['z',f[1]+w-40]
                                        break
                        if self.spieler[self.s-1].alleblockiert(w):
                            break


                    if w==6:
                        self.draw()
                        self.zug()



            w=r.randint(1,6)
            print("Spieler ",self.s," hat eine ",w," gewürfelt.")

            if self.spieler[self.s-1].lochfreimachen() and not self.spieler[self.s-1].blockiert(['b',w]) and self.spieler[self.s-1].jemandzuhause():
                lochfreimachen()
            else:
                nichtlochfreimachen()


        if self.spieler[self.s-1].bahnleer():#bahnleer oder bahnnichtleer
            bahnleer()
        else:
            nichtbahnleer()

    def end(self):
        end=False
        for s in self.spieler:
            if s.figuren[0][0]==s.figuren[1][0]==s.figuren[2][0]==s.figuren[3][0]=='z':
                end=True
        
        return end


screen=pg.display.set_mode((800,800))

spiel=menschaergerdichnicht()
spiel.main()