import random as r
import pygame as pg

def is_sorted(list):
    for i in range(len(list)-1):
        if list[i]>list[i+1]:
            return False
    return True

def draw(list,marked=[],border=10):
    for event in pg.event.get():
        if event.type==pg.QUIT:
            pg.quit()
            exit()

    width=(screen_width-2*border)/(2*len(list)-1)
    height=(screen_height-2*border)/max(list)

    screen.fill([255,255,255])

    for i,value in enumerate(list):
        pg.draw.rect(screen,[255,0,0],[border+i*2*width,screen_height-border-value*height,width,height*value])
    for i in marked:
        value=list[i]
        pg.draw.rect(screen,[0,255,0],[border+i*2*width,screen_height-border-value*height,width,height*value])

    pg.display.flip()

def get_random_list(n=100,max=100):
    random_list=[]
    for i in range(n):
        random_list.append(r.randint(1,max))
    return random_list

#sorting algorithms
def selection_sort(unsorted_list,graphic=True,time_buffer=100):
    pivot=0
    while pivot<len(unsorted_list):
        i=pivot
        smallest=2**14
        smallest_index=pivot
        while i<len(unsorted_list):
            if unsorted_list[i]<smallest:
                smallest=unsorted_list[i]
                smallest_index=i
            i+=1
        
        unsorted_list[smallest_index]=unsorted_list[pivot]
        unsorted_list[pivot]=smallest
        if graphic:
            draw(unsorted_list,[pivot])
            pg.time.delay(time_buffer)

        pivot+=1
    
    return unsorted_list

def bubble_sort(unsorted_list,graphic=True,time_buffer=10):
    iterations=0
    while not is_sorted(unsorted_list):
        for i in range(len(unsorted_list)-1-iterations):
            if graphic:
                draw(unsorted_list,[i,i+1])
                pg.time.delay(time_buffer)
            if unsorted_list[i]>unsorted_list[i+1]:
                temp=unsorted_list[i+1]
                unsorted_list[i+1]=unsorted_list[i]
                unsorted_list[i]=temp

        iterations+=1    
        
    if graphic:
        draw(unsorted_list)

    return unsorted_list,iterations

def quick_sort(unsorted_list,left=0,right=None,time_buffer=100):
    
    if right==None:
        right=len(unsorted_list)
    
    if right-left<2:
        return unsorted_list
    
    draw(unsorted_list,marked=[left,right-1])
    pg.time.delay(time_buffer)

    section=unsorted_list[left:right]
    del unsorted_list[left:right]

    pivot=section[0]
    pivot_position=0
    i=1
    while i<len(section):
        if section[i]<pivot:
            temp=section[i]
            section.pop(i)
            section.insert(0,temp)
            pivot_position+=1
        
        i+=1
    
    unsorted_list=unsorted_list[:left]+section+unsorted_list[left:]

    unsorted_list=quick_sort(unsorted_list,left,left+pivot_position)
    unsorted_list=quick_sort(unsorted_list,left+pivot_position+1,right)

    return unsorted_list




pg.init()
pg.display.set_caption("Sorting")
screen_width,screen_height=1500,500
screen=pg.display.set_mode([screen_width,screen_height])

random_list=get_random_list(100,1000)
sorted_list=bubble_sort(random_list)


draw(sorted_list)
run=True
while run:
    for event in pg.event.get():
        if event.type==pg.QUIT:
            pg.quit()
            run=False

