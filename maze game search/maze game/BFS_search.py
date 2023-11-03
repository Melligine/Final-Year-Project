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
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            currCell = queue.pop(0)

            if currCell == self.finish:
                path = []
                while currCell != self.maze:
                    path.append = currCell
                    currCell = parents[currCell]
            for direction in directions:
                if smallMap.small_maze[currCell][direction] == True:
                    childCell = (currCell[0] + directions[direction][0], 
                                 currCell[1] + directions[direction][1])
                    queue.append(childCell)
                    explored.append(childCell)
                    parents[childCell] = currCell
