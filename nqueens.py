def init(n):
    feld=[[]]

    for i in range(n):
        for j in range(n):
            feld[i].append(0)
        
        feld.append([])

    feld.remove([])

    return feld

def printout(feld):
    for zeile in feld:
        for element in zeile:
            print(element," ",end="")
        
        print()
    
    print()
    print()
    
def isValid(feld,pos):
    
    def verkleinern(x,y):
        x-=1
        y-=1
        
        return [x,y]
    
    def veraendern(x,y):
        x-=1
        y+=1
        
        return [x,y]
        
    
    isValid=True
    
    #zur Seite
    if feld[pos[0]].count(1)>=1:
        isValid=False
    
    #in der Spalten
    anzahl=0
    for i in range(len(feld)):
        if feld[i][pos[1]]==1:
            anzahl+=1
    
    if anzahl>=1:
        isValid=False
    
    #unten rechts diagonal
    x=pos[1]
    y=pos[0]
    
    while y>0 and x>0:
        [x,y]=verkleinern(x,y)
        
    while x<len(feld) and y<len(feld):
        if feld[y][x]==1:
            isValid=False
        x+=1
        y+=1
    
    #oben rechts diagonal
    
    x=pos[1]
    y=pos[0]    
       
    while x>0 and y<len(feld)-1:
        [x,y]=veraendern(x,y)
        
    while x<len(feld) and y>=0:
        if feld[y][x]==1:
            isValid=False
        
        y-=1
        x+=1
        
    return isValid
    
def isfull(feld):
    isfull=True
    
    for i in range(len(feld)):
        if not 1 in feld[i]:
            isfull=False
    
    return isfull

def solve(feld,zeile,spalte):
    
    if isfull(feld):
        printout(feld)
    else:    
        if isValid(feld,(zeile,spalte)):
            
            feld[zeile][spalte]=1
            
            if spalte<len(feld)-1:
                solve(feld,zeile,spalte+1)
            else:
                if zeile<len(feld)-1:
                    solve(feld,zeile+1,0)

            
            feld[zeile][spalte]=0
            
            if spalte<len(feld)-1:
                solve(feld,zeile,spalte+1)
            else:
                if zeile<len(feld)-1:
                    solve(feld,zeile+1,0)
            
        else:
            if spalte<len(feld)-1:
                solve(feld,zeile,spalte+1)
            else:
                if zeile<len(feld)-1:
                    solve(feld,zeile+1,0)

n=8 #size of the chess board

feld=init(n)

solve(feld,0,0)