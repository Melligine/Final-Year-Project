from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()
Line = 40

class BFS_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def bfs_Search(self):
        explored = set()
        queue = [self.start]
        parents = {}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []

        while queue:
            currCell = queue.pop(0)

            if currCell == self.finish:
                while currCell != self.start:
                    path.append(currCell)
                    currCell = parents[currCell]
                path.reverse()
                return path

            for direction in directions:
                childCell = (currCell[0] + direction[0], 
                             currCell[1] + direction[1])

                if not smallMap.wall_collision(childCell[0], childCell[1]):
                    if childCell not in explored:
                        queue.append(childCell)
                        explored.add(childCell)
                        parents[childCell] = currCell
            
        self.start, self.finish = smallMap.start_point()
        return explored
        


        

