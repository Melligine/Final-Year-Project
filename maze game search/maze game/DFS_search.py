from Maps import Map
from player import Player

player = Player(map)
map = Map()
Line = 30

"""
DFS_Search class contains 2 functions, one of which is to search for the path from the start to the finish using the DFS algorithm and the other function 
is to search for the optimal path from the start to the finish using the DFS algorithm. DFS is where you search deep into a branch and do not move to the next 
branch until you have reached the end of the current branch.
"""
class DFS_Search:
    """
    Initializes the start and finish points of the DFS algorithm.
    """
    def __init__(self):
        self.start = None
        self.finish = None

    """
    Performs the DFS algorithm to find the path from the start to the finish.

    Params: map which is an instance of the map class.

    Return: A list of coordinates which is the path the DFS algorithm took to reach the finish point.
    """
    def dfs_Search(self, map):
        self.map = map
        explored = set()
        stack = [(self.start[0] // Line, self.start[1] // Line)]
        parents = {}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []
        path_pos = []

        while stack:
            currCell = stack.pop()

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

                    if not map.wall_collision(childCell_pos[0], childCell_pos[1]):
                        if childCell not in explored:
                            stack.append(childCell)
                            parents[childCell] = currCell
                            path.append(childCell)

        self.start, self.finish = map.start_point()
        return explored
    
    """
    Performs a DFS search to find the optimal path from the start to the finish.

    Params: map which is an instance of the map class.

    Return: A list of coordinates which is the optimal path the DFS algorithm took to reach the finish point.
    """
    def dfs_Optimal_Search(self, map):
        self.map = map
        self.start, self.finish = map.start_point()
        start_grid = (self.start[0] // Line, self.start[1] // Line)
        finish_grid = (self.finish[0] // Line, self.finish[1] // Line)
        explored = set()
        stack = [start_grid]
        parents = {start_grid: None}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []
        
        while stack:
            currCell = stack.pop()
            
            if currCell == finish_grid:
                while currCell:
                    path.append(currCell)
                    currCell = parents[currCell]
                path.reverse()
                path_pos = [(x * Line + Line // 2, y * Line + Line // 2) for x, y in path]
                return path_pos

            explored.add(currCell)
            
            for direction in directions:
                childCell = (currCell[0] + direction[0], 
                             currCell[1] + direction[1])
                childCell_pos = (childCell[0] * Line, 
                                 childCell[1] * Line)

                if not map.wall_collision(childCell_pos[0], childCell_pos[1]) and childCell not in explored and childCell not in stack:
                    if childCell not in explored:
                        stack.append(childCell)
                        explored.add(childCell)
                        parents[childCell] = currCell

        self.start, self.finish = map.start_point()
        return explored