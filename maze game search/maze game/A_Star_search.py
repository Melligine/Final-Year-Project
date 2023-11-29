from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()
Line = 40

class A_Star_Search:
    def __init__(self):
        self.start = None
        self.finish = None