class Map:
    def __init__(self):
        self.finish = None
        self.start = None
        self.Line = 30
        
        self.small_maze = [

            "###############",
            "#F151431#21425#",
            "#5#####2###2#2#",
            "#5#2111114#2#1#",
            "#5#2#######1#2#",
            "#5#4#0000001#5#",
            "#5#1#######5#2#",
            "#5#152111321#1#",
            "#5#4#######5#5#",
            "#500000#1252#4#",
            "#5######1####2#",
            "#55#55534111#4#",
            "####5####2###4#",
            "#123435552141S#",
            "###############"
        ]

        self.medium_maze = [
            "####################",
            "#F43312541111321244#",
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
            "#322#2125231312352S#",
            "####################"
        ]

        self.large_maze = [
            "##############################",
            "#F#41252312415523412412312412#",
            "#5##########################2#",
            "#55231243124521322211124####2#",
            "#5#4#####4#############123524#",
            "#5#1#####4#############2######",
            "#5#2#221412545213123452421241#",
            "#5#####2#2################4###",
            "#5#131#4#1#441231124212412125#",
            "#2#1#3#1#2#1############4#2#2#",
            "#4#5#4#2#2#3#2551521412#1#4#5#",
            "###4###2###2#4##########2#1#1#",
            "#411114123521225421111215#2#1#",
            "#1#################2######4#1#",
            "#55211432134531243215345123#1#",
            "#5###1####3###################",
            "#5#2#5#5234312241251431#21425#",
            "#1#5#2######4#1#5#####2###2#2#",
            "#4#4#221121#2#2#5#2111114#2#1#",
            "#3#2#1####2#1#4#5#2#######1#2#",
            "#1#2#3123#1###5#5#4#0000001#5#",
            "#4#1#4####55212#5#1#######5#2#",
            "#3#235132###4###5#152111321#1#",
            "#2########21212#5#4#######5#5#",
            "#1232154242#2#5#500000#1252#4#",
            "##########3#2#1#5######1####2#",
            "#4123221113#1#2#55#55534111#4#",
            "#5##########2#4####5####2###4#",
            "#5#5212321323432123435552141S#",
            "##############################"
        ]

        self.current_map = self.small_maze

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
    
    def tile_cost(self, x, y):
        if 0 <= (y // self.Line) < len(self.current_map) and 0 <= (x // self.Line) < len(self.current_map[0]):
            cell_value = self.current_map[y // self.Line][x // self.Line]
            cost_values = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5}
            return cost_values.get(cell_value, 0)
        else:
            return 0
    
    def update_map(self, new_map):
        self.current_map = new_map
        self.start, self.finish = self.start_point()
    
    def find_corners(self):
        corners = [
            (0, 0),
            (0, (len(self.current_map[0]) - 1) * self.Line - 30),
            ((len(self.current_map) - 1) * self.Line - 30, 0),
            ((len(self.current_map) - 1) * self.Line - 30, (len(self.current_map[0]) - 1) * self.Line - 30)
        ]
        return corners
    
    def map_size(self):
        height = len(self.current_map) * self.Line
        width = len(self.current_map[0]) * self.Line
        return width, height


