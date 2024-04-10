from Maps import Map
from player import Player
from BFS_search import BFS_Search
import heapq

player = Player(map)
map = Map()
BFS_search = BFS_Search()
Line = 30

"""
A_Star_Search class contains multiple search algorithms which are different forms of A* search which find paths in different
such regular A*, A* that touches all 4 corners and A* that touches all tiles in the maze.
"""
class A_Star_Search:
    """
    Initializes the start and finish points of the A* algorithm.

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
    Performs the A* algorithm to find the path from the start to the finish using one of the 2 heuristic functions.

    Params: heuristic_function (tuple) which is the heuristic function used to calculate the value of each cell,
            map which is an instance of the map class, start which is the starting point of the algorithm.

    Returns: A list of coordinates which is the path the A* algorithm took to reach the finish point.
    """
    def a_star_Search(self, heuristic_function, map, start):
        self.map = map
        self.start = start
        explored = set()
        g_cost = {self.start: 0}
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        heap = [(0 + heuristic_function(self.start), 0, self.start)]
        parents = {self.start: None}

        while heap:
            _, curr_g_cost, currCell = heapq.heappop(heap)
            if currCell in explored:
                continue

            explored.add(currCell)

            if currCell == self.finish:
                path = []
                while currCell != self.start:
                    path.append(currCell)
                    currCell = parents[currCell]
                path.reverse()
                return path

            for direction in directions:
                next_node = (currCell[0] + direction[0] * self.map.Line, 
                             currCell[1] + direction[1] * self.map.Line)

                if not self.map.wall_collision(next_node[0], next_node[1]):
                    next_g_cost = curr_g_cost + self.map.tile_cost(next_node[0], next_node[1])
                    if next_node not in g_cost or next_g_cost < g_cost[next_node]:
                        g_cost[next_node] = next_g_cost
                        f_cost = next_g_cost + heuristic_function(next_node)
                        heapq.heappush(heap, (f_cost, next_g_cost, next_node))
                        parents[next_node] = currCell

        return []
    
    """
    Performs the A* algorithm to find the path from the start to the finish while touching all 4 corners using one of the heuristic functions.

    Params: heuristic_function (tuple) which is the heuristic function used to calculate the value of each cell,
            map which is an instance of the map class.
        
    Returns: list of coordinates which is the path the A* algorithm took to reach the finish point while touching all 4 corners.
    """
    def a_star_search_corners(self, heuristic_function, map):
        self.map = map
        corners_touched = set()
        corners = set(map.find_corners())
        currCell_corners = self.start
        corners_path = []

        while corners_touched != corners:
            #print(f"Corners touched: {corners_touched}, Total corners: {corners}")
            next_corner =  None
            next_path = None
            for corner in corners:
                if corner not in corners_touched:
                    self.finish = corner
                    self.start = currCell_corners
                    path = self.a_star_Search(heuristic_function, map)
                    if next_path is None or len(path) < len(next_path):
                        next_path = path
                        next_corner = corner
            
            if next_path:
                corners_path.extend(next_path)
                corners_touched.add(next_corner)
                currCell_corners = next_corner

        self.start, self.finish = map.start_point()
        print(f"CORNER PATH = {corners_path}")
        return corners_path
    
    """
    Performs the A* algorithm to find the path from the start to the finish while touching all food tiles using one of the heuristic functions.

    Params: heuristic_function (tuple) which is the heuristic function used to calculate the value of each cell.

    Returns: A tuple of coordinates which is the path the A* algorithm took to touch all food tiles.
    """
    def a_star_search_food(self, heuristic_function, map):
        self.map = map
        untouched = set()
        for y in range(len(map.current_map)):
            for x in range(len(map.current_map[0])):
                if map.current_map[y][x] not in '#':
                    untouched.add((x * map.Line, y * map.Line))

        visited_cells = set()
        self.start, _ = map.start_point()
        paths = []

        while untouched:
            closest_tile, min_dist = None, float('inf')
            for pos in untouched:
                distance = heuristic_function(pos)
                if distance < min_dist:
                    closest_tile, min_dist = pos, distance

            self.finish = closest_tile
            path = self.a_star_Search(heuristic_function, self.map, self.start)
            paths.extend(path)
            self.start = path[-1]
            for step in path:
                visited_cells.add(step)
                if step in untouched:
                    untouched.remove(step)

        return paths
    