from smallMap import SmallMap
from player import Player

player = Player()
smallMap = SmallMap()

class DFS_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def dfs_Search(self):
        explored = set()
        stack = [self.start]
        parents = {}
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        simplified_path = []

        while stack:
            currCell = stack.pop()

            if currCell == self.finish:
                path = []
                while currCell != self.start:
                    path.append(currCell)
                    currCell = parents[currCell]
                path.reverse()
                for location in path:
                    x, y = location
                    if x % 20 == 0 and y % 20 == 0:
                        simplified_path.append(location)
                print("Filtered Path:", simplified_path)
                break

            for direction in directions:
                childCell = (currCell[0] + direction[0], 
                             currCell[1] + direction[1])

                if childCell not in explored:
                    stack.append(childCell)
                    explored.add(childCell)
                    parents[childCell] = currCell
            
        self.start, self.finish = smallMap.start_point()