import pygame as pg

class Maze():
    def __init__(self, node_size, display_width, display_height, start = (-1, -1), target = (-1, -1)) -> None:
        self.width = int(display_width / node_size)
        self.height = int(display_height / node_size)

        self.start = start
        self.target = target

        self.blocked = []
        self.visited = []
        self.stack = []

        self.node_size = node_size

        self.display_width = display_width
        self.display_height = display_height

        self.screen = pg.display.set_mode((display_width, display_height))
    
    def draw(self) -> None:
        
        self.screen.fill((0,0,0))

        for node in self.blocked:
            pg.draw.ellipse(self.screen, (255, 0, 0), [node[0] * self.node_size, node[1] * self.node_size, self.node_size, self.node_size])
        for section in self.visited:
            pg.draw.ellipse(self.screen, (255, 255, 255), [section[0][0] * self.node_size, section[0][1] * self.node_size, self.node_size, self.node_size])
        for section in self.stack:
            pg.draw.ellipse(self.screen, (150, 150, 150), [section[0][0] * self.node_size, section[0][1] * self.node_size, self.node_size, self.node_size])
        
        pg.draw.ellipse(self.screen, (0, 255, 0), [self.start[0] * self.node_size, self.start[1] * self.node_size, self.node_size, self.node_size])
        pg.draw.ellipse(self.screen, (0, 255, 0), [self.target[0] * self.node_size, self.target[1] * self.node_size, self.node_size, self.node_size])

        pg.display.flip()

    def dijkstra_step(self):
        pass


maze = Maze(40, 800, 800)
maze.draw()

run = True
while run:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False

pg.quit()