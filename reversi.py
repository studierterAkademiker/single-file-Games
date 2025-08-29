import pygame as pg

weights=[
    [20,-5,5,4,4,5,-5,20],
    [-5,-10,2,2,2,2,-10,-5],
    [5,1,3,3,3,3,1,5],
    [4,1,3,3,3,3,1,4],
    [4,1,3,3,3,3,1,4],
    [5,1,3,3,3,3,1,5],
    [-5,-10,2,2,2,2,-10,-5],
    [20,-5,5,4,4,5,-5,20]
]
    


def draw_board(board,grph): #draws the board in the console or in pygame, returns nothing
    u="   "
    for i in range(8):
        u+="  "+str(i)
    
    print(u)
    print("-"*29)
    for i in range(8):
        line=str(i)+" |"
        for j in range(8):
            if board[i][j]!=-1:
                line+=" "
            line+=" "
            line+=str(board[i][j])
        print(line)
    
    print("-"*29)
    
    if grph:
        colors=[[0,100,0],[255,255,255],[0,0,0]]
        screen.fill(colors[0])

        #lines
        for i in range(7):
            pg.draw.line(screen,[0,0,0],[(i+1)*100,0],[(i+1)*100,800])
            pg.draw.line(screen,[0,0,0],[0,(i+1)*100],[800,(i+1)*100])
        
        #stones
        for i in range(8):
            for j in range(8):
                if board[i][j]!=0:
                    pg.draw.ellipse(screen,colors[board[i][j]],[j*100+5,i*100+5,90,90])

        pg.display.flip()

def is_valid(board,pl,x,y): #checks if a move is valid, returns boolean
    if board[y][x]!=0: #check if field is empty
        return False
    directions=[[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1]] #8 directions to test
    for dir in directions:
        
        if not(0<=x+dir[0]<8 and 0<=y+dir[1]<8): #if indexes dont stay in the field
            continue #skip this dir
        if not(board[y+dir[1]][x+dir[0]]==pl*-1): #if neighbour is not an enemy
            continue #skip this dir
        
        d=2 #we have already checked d=1 (enemy) so lets go to the next
        end=False
        while not end:
            if not(0<=x+d*dir[0]<8 and 0<=y+d*dir[1]<8): #if indexes dont stay in the field
                break
            if board[y+d*dir[1]][x+d*dir[0]]==pl: #if we reached another friend
                return True #thats a valid move
            elif board[y+d*dir[1]][x+d*dir[0]]==0: #if its interrupted
                break

            d+=1

    return False

def set(brd, pl, x, y): #sets the move, impliying that its valid, returns board
    directions=[[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1]] #8 directions to test
    for dir in directions:
        
        if not(0<=x+dir[0]<8 and 0<=y+dir[1]<8): #if indexes dont stay in the field
            continue #skip this dir
        if not(brd[y+dir[1]][x+dir[0]]==pl*-1): #if neighbour is not an enemy
            continue #skip this dir
        
        d=2 #we have already checked d=1 (enemy) so lets go to the next
        end=False
        while not end:
            if not(0<=x+d*dir[0]<8 and 0<=y+d*dir[1]<8): #if indexes dont stay in the field
                break
            if brd[y+d*dir[1]][x+d*dir[0]]==pl: #if we reached another friend
                end=True
            elif brd[y+d*dir[1]][x+d*dir[0]]==0: #if its interrupted
                break

            d+=1
        
        if not end: #if search for end was unsuccessful
            continue #check next direction

        for i in range(d-1): #set the move
            brd[y+i*dir[1]][x+i*dir[0]]=pl
    
    return brd

def full(board): #checks if there are zeros left, returns boolean
    b=[]
    for i in range(8):
        b+=board[i]
    if b.count(0)==0:
        return True
    else:
        return False

def score(board,weights,pl): #calculates the score, returns int
    sc=0
    for i in range(8):
        for j in range(8):
            sc+=board[i][j]*weights[i][j]

    return sc*pl

def copy_board(brd): #deepcopies a board, returns new board
    brd_c=[]
    for i in range(8):
        brd_c.append(brd[i].copy())
    return brd_c

def all_possible_moves(board,pl): #returns an array of [x,y] paires
    all_moves=[]
    for y in range(8):
        for x in range(8): #loop over every field
            if is_valid(board,pl,x,y): #if its allowed to set there
                all_moves.append([x,y])
    return all_moves

def move_possible(board,pl):
    return all_possible_moves(board,pl)!=[] #if all possible moves isnt empty

def win(board,pl):
    if move_possible(board,-1) or move_possible(board,1):
        return 0

    sum=0
    for i in range(8):
        for j in range(8):
            sum+=board[i][j]
    if sum<0:
        return -pl
    if sum==0:
        return 0
    if sum>0:
        return pl


class human():
    pl=None
    def __init__(self,pl):
        self.pl=pl

    def move(self,brd,depth,graphic): #returns x and y
        #brd and depth are useless, but needed to be compatible with computer.move()
        if not graphic:
            inp=input("enter your move player "+str(self.pl)+":")
            if inp=="exit":
                return False
            x=int(inp[0])
            y=int(inp[-1])
            return x,y
        else:
            inp=True
            while inp:
                for event in pg.event.get():
                    if event.type==pg.QUIT:
                        pg.quit()
                        return "exit"
                    if event.type==pg.MOUSEBUTTONDOWN:
                        x_cor,y_cor=pg.mouse.get_pos()
                        x=int(x_cor/100)
                        y=int(y_cor/100)
                        return x,y

class computer():
    pl=0
    def __init__(self,pl):
        self.pl=pl  

    #determines the best move via minimax algorithm
    def move(self,main_board,depth,graphic):
        #graphic is useless here

        def maximum(brd,d,alpha,beta):
            all_moves=all_possible_moves(brd,self.pl)
            if all_moves==[]: #if no moves found
                if move_possible(brd,-self.pl): #but the other one can move
                    return minimum(copy_board(brd),d,alpha,beta) #let him move
                else: #if no one can move
                    return 1000*win(brd,self.pl),None #lets see who wins

            best_move=None
            highscore=-9999

            for move in all_moves: #loop over all moves
                brd_c=set(copy_board(brd),self.pl,move[0],move[1]) #play the move
                if d<=0: #if we are at the bottom
                    sc=score(brd_c,weights,self.pl) #calculate situation
                else: #if not
                    sc,wm=minimum(brd_c,d-1,alpha,beta) #go deeper
                
                #explanation for alpha beta pruning see wikipedia article and graphic
                if sc>=beta: #beta cut
                    return sc,move #no need to dig further
                
                if sc>alpha: #that information is passed forward to the next minimizing move
                    alpha=sc 

                if sc>highscore: #if a better move is found
                    highscore=sc 
                    best_move=move #save
                
            return highscore,best_move

        def minimum(brd,d,alpha,beta):
            #explanation see maximum()
            all_moves=all_possible_moves(brd,-self.pl)
            worst_move=None
            lowscore=9999
            if all_moves==[]:
                if move_possible(brd,self.pl):
                    return maximum(copy_board(brd),d,alpha,beta)
                else:
                    return 1000*win(brd,pl),None
            
            for move in all_moves:
                brd_c=set(copy_board(brd),-self.pl,move[0],move[1])
                if d<=0:
                    sc=score(brd_c,weights,self.pl)
                else:
                    sc,bm=maximum(brd_c,d-1,alpha,beta)

                if sc<=alpha: #alpha cut
                    return sc,move
                
                if sc<beta: #that information is passed on to the next maximizing move
                    beta=sc

                if sc<lowscore:
                    lowscore=sc
                    worst_move=move
            return lowscore,worst_move
        
        hs,bm=maximum(main_board,depth,-9999,9999)
        if bm!=None:
            return bm


graphic=True
run=True
depth = 0

while run:
    
    print()
    inp=True #getting all pre game input in the console
    while inp:
        ac= "n" #input("against computer? ( /n): ")
        if ac=="y" or ac=="":
            s= "y" #input("first one to move? ( /n): ")
            if s=="y" or s=="":
                players=[None,human(1),computer(-1)]
            elif s=="n":
                players=[None,computer(1),human(-1)]
            else:
                print("unvalid input, try again.")
                continue

            d="6" #input("strength of computer (1-6): ") 
            if d.isdigit():
                depth=int(d)
            else:
                print("unvalid input, try again.")
                continue
        elif ac=="n":
            players=[None,human(1),human(-1)]
        else:
            print("unvalid input, try again.")

        gr="y" #input("graphic environment? ( /n): ")
        if gr=="y" or gr=="":
            graphic=True
            pg.init()
            screen=pg.display.set_mode([800,800])
            pg.display.set_caption("Reversi")
            break
        elif gr=="n":
            graphic=False
            pg.quit()
            break
        else:
            print("unvalid input, try again.")

    print("input completed")
    print()

    main_board=[[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0, -1,1,0,0,0],[0,0,0,1, -1,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0]]
    draw_board(main_board,graphic)
    pl=1

    game=True
    while game:
        if move_possible(main_board,pl): #if there exists a move
            inp=players[pl].move(main_board,depth,graphic) #get what either the human or computer has produced
            if inp=="exit": #if human wants to exit
                game=False
                run=False
            else:
                x,y=inp #else there was an input consisting of 2 coordinates
                if is_valid(main_board,pl,x,y): 
                    main_board=set(main_board,pl,x,y) #set the valid move
                    draw_board(main_board,graphic) #draw the board
                    print("Player ",pl," moved at ",x,y)
                    pl=-pl #change the player
                else:
                    print("unvalid move. try again")
        else:
            if move_possible(main_board,-pl): #if the opponent has moves available
                print("no move available for you")
                print("you have been skipped.")
                pl=-pl #change player
            else: #if no one has moves available
                print("no move available at all")
                print("the game has ended.")
                print("Player ",win(main_board,1)," won")
                game=False #the game ends
                pg.quit()



