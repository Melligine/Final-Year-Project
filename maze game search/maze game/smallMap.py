
Line = 40

class SmallMap:
    def __init__(self):
        self.small_maze = [
            "###############",
            "#F000000#00000#",
            "#######0###0#0#",
            "#0#0000000#0#0#",
            "#0#0#######0#0#",
            "#0#0#0000000#0#",
            "#0#0#######0#0#",
            "#0#000000000#0#",
            "#0#########0#0#",
            "#000000#0000#0#",
            "#0######0####0#",
            "#000000#0000#0#",
            "####0#0##0###0#",
            "#0000#0000000S#",
            "###############"
        ]
        self.finish = None
        self.start = None
    
    Line = 40

    def wall_collision(self, x, y):
        Column = 0
        Row = 0

        if self.small_maze:
            for _ in self.small_maze:
                Column +=1

        if self.small_maze:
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

