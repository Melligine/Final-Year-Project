from Maps import Map
from player import Player
from BFS_search import BFS_Search
import heapq

player = Player(map)
map = Map()
BFS_search = BFS_Search()
Line = 30

"""
A_Star_Search class contains multiple search algorithms which are different forms of A* search.
"""
class A_Star_Search:
    """
    Initializes the start and finish points of the A* algorithm.
    """
    def __init__(self, map):
        self.map = map
        self.start, self.finish = self.map.start_point()

    """
    Calculates the manhattan heuristic value of the current cell.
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
    """
    def euclidean_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        return ((x ** 2) + (y ** 2)) ** 0.5
    
    """
    Performs the A* algorithm to find the path from the start to the finish using one of the 2 heuristic functions..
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
    """
    def a_star_search_food(self, heuristic_function):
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
    
    """
    Performs greedy search using one of the heuristic functions defined.
    """
    def greedy_search(self, heuristic_function):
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
    """
    def greedy_search_optimal(self, heuristic_function):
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
    