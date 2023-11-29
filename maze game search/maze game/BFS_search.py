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
        queue = [(self.start[0] // Line, self.start[1] // Line)]
        parents = {}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []
        path_pos = []

        while queue:
            currCell = queue.pop(0)

            if currCell == (self.finish[0] // Line, self.finish[1] // Line):
                for x, y in path:
                    path_pos.append((x * Line + Line // 2, y * Line + Line // 2))
                return path_pos

            if currCell not in explored:
                explored.add(currCell)

                for direction in directions:
                    childCell = (currCell[0] + direction[0], 
                                 currCell[1] + direction[1])
                    childCell_pos = (childCell[0] * Line, 
                                     childCell[1] * Line)

                    if not smallMap.wall_collision(childCell_pos[0], childCell_pos[1]):
                        if childCell not in explored:
                            queue.append(childCell)
                            parents[childCell] = currCell
                            path.append(childCell)
            
        self.start, self.finish = smallMap.start_point()
        return explored
        


        

