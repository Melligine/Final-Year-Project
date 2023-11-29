from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()
Line = 40

class A_Star_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def a_star_Search(self):
        explored = set()
        heap = [(0, self.start)]
        parents = {}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []