from Maps import Map
from player import Player

player = Player(map)
map = Map()
Line = 30

"""
BFS_Search class contains 2 functions, one of which is to search for the path from the start to the finish using the BFS algorithm and the other function 
is to search for the optimal path from the start to the finish using the BFS algorithm. BFS is where you search every node on a level starting at the top 
level of the tree and moving down level by level.
"""
class BFS_Search:
    """
    Initializes the start and finish points of the BFS algorithm.
    """
    def __init__(self):
        self.start = None
        self.finish = None
    
    """
    Performs the BFS algorithm to find the path from the start to the finish.

    Params: map which is an instance of the map class.

    Return: A list of coordinates which is the path the BFS algorithm took to reach the finish point.
    """
    def bfs_Search(self, map):
        self.map = map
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

                    if not map.wall_collision(childCell_pos[0], childCell_pos[1]):
                        if childCell not in explored:
                            queue.append(childCell)
                            parents[childCell] = currCell
                            path.append(childCell)
            
        self.start, self.finish = map.start_point()
        return explored
    
    """
    Performs a BFS search to find the optimal path from the start to the finish.

    Params: map which is an instance of the map class.

    Return: A list of coordinates which is the optimal path the BFS algorithm took to reach the finish point.
    """
    def bfs_Optimal_Search(self, map):
        self.map = map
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

                if not map.wall_collision(childCell[0], childCell[1]):
                    if childCell not in explored:
                        queue.append(childCell)
                        explored.add(childCell)
                        parents[childCell] = currCell
            
        self.start, self.finish = map.start_point()
        return explored
        


        

