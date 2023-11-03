from smallMap import SmallMap
from player import Player

from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()

class BFS_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def bfs_Search(self):
        explored = []
        queue = [self.start]
        self.start, self.finish = smallMap.start_point()
        parents = {}
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            currCell = queue.pop(0)

            if currCell == self.finish:
                path = []
                while currCell != self.start:
                    path.append(currCell)
                    currCell = parents[currCell]

            for direction in directions:
                childCell = (currCell[0] + direction[0], 
                             currCell[1] + direction[1])

                if smallMap.small_maze[childCell[0]][childCell[1]] == True:
                    if childCell not in explored:
                        queue.append(childCell)
                        explored.append(childCell)
                        parents[childCell] = currCell

        

