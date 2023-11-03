from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()

class BFS_Search:
    def __init__(self, maze):
        self.maze = maze
        self.start = None
        self.finish = None

    def bfs_Search(self):
        explored = []
        queue = [self.start]
        self.start, self.finish = smallMap.start_point(self.maze)
        parents = {}

        while queue:
            currCell = queue.pop(0)

            if currCell == self.finish:
                path = []
                while currCell != self.maze:
                    path.append = currCell
                    currCell = parents[currCell]
