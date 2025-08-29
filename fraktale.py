import pygame as pg
import math

l=800
p=0.75
d=8

screen=pg.display.set_mode((l,l))
screen.fill((255,255,255))

def dreieckfraktal(l,p,d):
    
    
    def rekursion(x,y,h,d):
        def dreieck(x,y,h):#x,y Koordinate; Höhe, depth
            s=h*2/math.sqrt(3)
            pg.draw.line(screen,[0,0,0],[x-s/2,y-h/2],[x+s/2,y-h/2])
            pg.draw.line(screen,[0,0,0],[x-s/2,y-h/2],[x,y+h/2])
            pg.draw.line(screen,[0,0,0],[x+s/2,y-h/2],[x,y+h/2])
        
        dreieck(x,y,h)

        if d>0:
            rekursion(x,y-h/2-h/4,h/2,d-1)
            rekursion(x+h/math.sqrt(3),y+h/4,h/2,d-1)
            rekursion(x-h/math.sqrt(3),y+h/4,h/2,d-1)


    h=p*l
    x=l/2
    y=l/2
    s=h*2/math.sqrt(3)

    pg.draw.line(screen,[0,0,0],[x-s/2,y+h/2],[x+s/2,y+h/2])
    pg.draw.line(screen,[0,0,0],[x-s/2,y+h/2],[x,y-h/2])
    pg.draw.line(screen,[0,0,0],[x+s/2,y+h/2],[x,y-h/2])

    rekursion(x,y+h/4,0.5*h,d)

    pg.display.flip()

def sechseckfraktal():
    def dreieck(up,x,y,h):
        if up:
            pg.draw.polygon(screen,[0,0,0],[[x-h/math.sqrt(3),y+h/2],[x+h/math.sqrt(3),y+h/2],[x,y-h/2]])
        else:
            pg.draw.polygon(screen,[0,0,0],[[x-h/math.sqrt(3),y-h/2],[x+h/math.sqrt(3),y-h/2],[x,y+h/2]])
           


    dreieck(False,400,400,200)
    dreieck(True,400,400,200)
    
    pg.display.flip()

dreieckfraktal(l,p,d)

run=True
while run:
    for event in pg.event.get():
        if event.type==pg.QUIT:
            run=False