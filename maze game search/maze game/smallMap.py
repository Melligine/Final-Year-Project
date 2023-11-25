
Line = 40
default_cost_value = 0

class SmallMap:
    def __init__(self):
        self.small_maze = [
            "###############",
            "#F151431#21425#",
            "#5#####2###2#2#",
            "#5#2111114#2#1#",
            "#5#2#######1#2#",
            "#5#4#0000001#5#",
            "#5#1#######5#2#",
            "#5#152111321#1#",
            "#5#########5#5#",
            "#500000#1252#4#",
            "#5######1####2#",
            "#555555#4111#4#",
            "####5#5##2###4#",
            "#1234#5552141S#",
            "###############"
        ]
        self.finish = None
        self.start = None
    
    Line = 40

    def wall_collision(self, x, y):
        Column = 0
        Row = 0

        for _ in self.small_maze:
            Column +=1

        for _ in self.small_maze[0]:
            Row +=1
        
        if (0 <= (x // self.Line) < Row and 0 <= (y // self.Line) < Column):
            return self.small_maze[y // self.Line][x // self.Line] == '#'

        return False
    
    def start_point(self):
        Row = 0
        for line in (self.small_maze): 
            Column = 0
            for char in (line):
                x = Row * (Line)
                y = Column * (Line)
                if char == 'F':
                    self.finish = (x, y)
                if char == 'S':
                    self.start = (x, y)
                Column += 1
            Row += 1
        return self.start, self.finish
    
    def tile_cost(self, x, y):
        cell_value = int(self.small_maze[y // self.Line][x // self.Line])
        cost_values = dict([('0', 0), ('1', 1), ('2', 2), ('3', 3), ('4', 4), ('5', 5)])
        return cost_values.get(cell_value, default_cost_value)
