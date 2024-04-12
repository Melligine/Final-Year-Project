"""
This file contains the Map class which is used to create the maze for the game. It contains the small, medium and large mazes
as well as many other functions which are used to interact with the maze in various ways.
"""
class Map:
    """
    Initializes the Map starting and finishing points, line size, and the different map sizes.
    """
    def __init__(self):
        self.finish = None
        self.start = None
        self.Line = 30
        
        self.small_maze = [

            "###############",
            "#S151431#21425#",
            "#5#####2###2#2#",
            "#5#211111412#1#",
            "#5#2#######1#2#",
            "#5#4#0000001#5#",
            "#5#1#######5#2#",
            "#5#152111321#1#",
            "#5#4#######5#5#",
            "#55555551252#4#",
            "#5######5####2#",
            "#55#55534111#4#",
            "####5####2###4#",
            "#123435552141F#",
            "###############"
        ]

        self.medium_maze = [
            "####################",
            "#S43312541111321244#",
            "#####3#4#2######2#2#",
            "#532#1#3#335123#1#1#",
            "#2###5#5######2###1#",
            "#5#1#5#5######11111#",
            "#5#2#5#1#315412#####",
            "#5#4#2###1########1#",
            "#5#1#15212121421452#",
            "#5#2##1#########2#3#",
            "#3#5##1##13313242#3#",
            "#5#3##3##2#1####1#4#",
            "#5#1325411#3#22#2#5#",
            "#1#1#####1#4##1#2#1#",
            "#2#4#43225#2##2#2###",
            "#1#1#######3##5#124#",
            "#2#424151232255###3#",
            "#4#3###3######1#1#2#",
            "#322#2125231312352F#",
            "####################"
        ]

        self.large_maze = [
            "##############################",
            "#S#41252312415523412412312412#",
            "#5##########################2#",
            "#55231243124521322211124####2#",
            "#5#4#####4#############123524#",
            "#5#1#####4#############2######",
            "#5#25221412545213123452421241#",
            "#5#####2#2################4###",
            "#5#131#4#1#441231124212412125#",
            "#2#1#3#1#2#1############4#2#2#",
            "#4#5#4#2#2#3#2551521412#1#4#5#",
            "###4###2###2#4##########2#1#1#",
            "#411114123521225421111215#2#1#",
            "#1#################2######4#1#",
            "#55211432134531243215345123#1#",
            "#5###1####3#############5#####",
            "#5#2#5#5234312241251431#21425#",
            "#1#5#2######4#1#5#####2###2#2#",
            "#4#4#221121#2#2#5#2111114#2#1#",
            "#3#2#1####2#1#4#5#2#######1#2#",
            "#1#2#3123#1###5#5#4#0000001#5#",
            "#4#1#4####55212#5#1#######5#2#",
            "#3#235132###4###5#152111321#1#",
            "#2########21212#5#4#######5#5#",
            "#1232154242#2#5#500000#125254#",
            "##########3#2#1#5######1####2#",
            "#4123221113#1#2#55#55534111#4#",
            "#5##########2#4####5####2###4#",
            "#5#5212321323432123435552141F#",
            "##############################"
        ]

        self.current_map = self.small_maze

    """
    Checks if a collision with a wall occurs at a given point.

    Params: x, y which are the collision points.

    Return: The collision between the player and the wall otherwise it returns False
    """
    def wall_collision(self, x, y):
        Column = 0
        Row = 0

        for _ in self.current_map:
            Column +=1

        for _ in self.current_map[0]:
            Row +=1
        
        if (0 <= (x // self.Line) < Row and 0 <= (y // self.Line) < Column):
            return self.current_map[y // self.Line][x // self.Line] == '#'

        return False
    
    """
    Finds the start and finish points of the current map.

    Return: A tuple that contains the coordinates of the start and finish points.
    """
    def start_point(self):
        Row = 0
        for self.line in (self.current_map): 
            Column = 0
            for char in (self.line):
                x = Row * (self.Line)
                y = Column * (self.Line)
                if char == 'F':
                    self.finish = (x, y)
                if char == 'S':
                    self.start = (x, y)
                Column += 1
            Row += 1
        return self.start, self.finish
    
    """
    Checks the cost of the tile from the maze.

    Params: x, y coordinates of the tile.

    Return: The cost of the tile depending on the number.
    """
    def tile_cost(self, x, y):
        if 0 <= (y // self.Line) < len(self.current_map) and 0 <= (x // self.Line) < len(self.current_map[0]):
            cell_value = self.current_map[y // self.Line][x // self.Line]
            cost_values = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5}
            return cost_values.get(cell_value, 0)
        else:
            return 0
        
    """
    Updates the map and start and finish points depending on the current map.

    Params: The new map that will be used to update the current map.
    """
    def update_map(self, new_map):
        self.current_map = new_map
        self.start, self.finish = self.start_point()

    """
    Locates the corner points of the current map.

    Return: LKist of tuples that contains the coordinates of the corner points of the current map.
    """
    def find_corners(self):
        corners = [
            (0, 0),
            (0, (len(self.current_map[0]) - 1) * self.Line - 30),
            ((len(self.current_map) - 1) * self.Line - 30, 0),
            ((len(self.current_map) - 1) * self.Line - 30, (len(self.current_map[0]) - 1) * self.Line - 30)
        ]
        return corners
    
    """
    Calculates the size of the current map

    Return: A tuple that contains the height and width of the current map.
    """
    def map_size(self):
        height = len(self.current_map) * self.Line
        width = len(self.current_map[0]) * self.Line
        return width, height


