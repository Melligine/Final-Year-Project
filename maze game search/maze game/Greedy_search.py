from Maps import Map
from player import Player
from BFS_search import BFS_Search
import heapq

player = Player(map)
map = Map()
BFS_search = BFS_Search()
Line = 30

"""
Greedy_Search class contains 2 functions, one of which is to touch all tiles in the maze while the other is to find the most optimal path from start to finish.
"""
class Greedy_Search:
    """
    Initializes the start and finish points of the Greedy Search algorithm.

    Params: map which is an instance of the map class.
    """
    def __init__(self, map):
        self.map = map
        self.start, self.finish = self.map.start_point()

    """
    Calculates the manhattan heuristic value of the current cell.

    Params:currCell (tuple) which is the current cell with coordinates x, y

    Returns: int which is the manhattan distance from the current cell to the finish tile.
    """
    def manhattan_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        
        if x > 0:
            return x + y
        elif y > 0:
            return -x + y
        else:
            return -x - y
        
    """
    Calculates the euclidean heuristic value of the current cell.

    Params:currCell (tuple) which is the current cell with coordinates x, y

    Returns: float which is the euclidean distance from the current cell to the finish tile.
    """
    def euclidean_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        return ((x ** 2) + (y ** 2)) ** 0.5
    
    """
    Performs greedy search using one of the heuristic functions defined.

    Params: heuristic_function (tuple) which is the heuristic function used to calculate the value of each cell.

    Returns: A list of coordinates which is the path the greedy search algorithm took to touch all tiles.
    """
    def greedy_search(self, heuristic_function, map):
        self.map = map
        explored = set()
        heap = [(0, self.start)]
        parents = {self.start: None}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []

        while heap:
            _, currCell = heapq.heappop(heap)
            if currCell not in explored:
                explored.add(currCell)
                path.append(currCell)

                for direction in directions:
                    childCell = (currCell[0] + direction[0] * Line, 
                                currCell[1] + direction[1] * Line)
                    if not map.wall_collision(childCell[0], childCell[1]) and childCell not in explored:
                        heapq.heappush(heap, (heuristic_function(childCell), childCell))
                        parents[childCell] = currCell

        return path
    
    """
    Performs greedy search to find the optimal path from the start to the finish using one of the heuristic functions defined.

    Params: heuristic_function (tuple) which is the heuristic function used to calculate the value of each cell.

    Returns: A list of coordinates which is the path that that the greedy optimal search took get from start to finish.
    """
    def greedy_search_optimal(self, heuristic_function, map):
        self.map = map
        explored = set()
        heap = [(heuristic_function(self.start), self.start)]
        parents = {self.start: None}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []

        while heap:
            _, currCell = heapq.heappop(heap)

            if currCell == self.finish:
                while currCell:
                    path.append(currCell)
                    currCell = parents[currCell]
                path.reverse()
                return path[1:]

            if currCell not in explored:
                explored.add(currCell)

                for direction in directions:
                    childCell = (currCell[0] + direction[0], 
                                currCell[1] + direction[1])

                    if not map.wall_collision(childCell[0], childCell[1]) and childCell not in explored:
                        heapq.heappush(heap, (heuristic_function(childCell), childCell))
                        parents[childCell] = currCell

        self.start, self.finish = map.start_point()
        return []