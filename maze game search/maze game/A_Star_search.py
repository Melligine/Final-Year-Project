from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()
Line = 40

class A_Star_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def manhattan_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        
        if x > 0:
            return x + y
        elif y > 0:
            return -x + y
        else:
            return -x - y
        
    def euclidean_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        return ((x * x) + (y * y)) ** 0.5

    def a_star_Search(self):
        explored = set()
        heap = [(0, self.start)]
        parents = {}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []