from Maps import Map
from player import Player
import heapq

player = Player(map)
map = Map()
Line = 30

class A_Star_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def manhattan_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        
        if x > 0:
            return x + y
        elif y > 0:
            return -x + y
        else:
            return -x - y
        
    def euclidean_heuristic_function(self, currCell):
        x = currCell[0] - self.finish[0]
        y = currCell[1] - self.finish[1]
        return ((x * x) + (y * y)) ** 0.5
    
    def find_corners(self):
        rows = len(map.current_map)
        columns = len(map.current_map[0])
        corners = [(0, 0), (0, columns - 1), (rows - 1, 0), (rows - 1, columns - 1)]
        return corners

    def a_star_Search(self, heuristic_function):
        explored = set()
        heap = [(0, self.start)]
        parents = {}
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        path = []

        while heap:
            cost, currCell = heapq.heappop(heap)

            if currCell == self.finish:
                while currCell != self.start:
                    path.append(currCell)
                    cost, currCell = parents[currCell]
                path.reverse()
                return path

            for direction in directions:
                childCell = (currCell[0] + direction[0], 
                             currCell[1] + direction[1])

                if not map.wall_collision(childCell[0], childCell[1]):
                    if childCell not in explored:
                        g_cost = cost + int(map.tile_cost(childCell[0], childCell[1]))
                        h_cost = heuristic_function(childCell)
                        total_cost = g_cost + h_cost
                        heap.append((total_cost, childCell))
                        explored.add(childCell)
                        parents[childCell] = total_cost, currCell
        
        self.start, self.finish = map.start_point()
        return explored
    
    def a_star_search_corners(self, heuristic_function):
        corners_touched = set()
        corners = self.find_corners()
        currCell_corners = self.start
        corners_path = []

        while corners_touched != corners:
            next_corner =  None
            next_path = None
            for corner in corners:
                if corner not in corners_touched:
                    self.finish = corner
                    self.start = currCell_corners
                    path = self.a_star_Search(heuristic_function)
                    if next_path is None or len(path) < len(next_path):
                        next_path = path
                        next_corner = corner
            
            if next_path:
                corners_path.extend(next_path)
                corners_touched.add(next_corner)
                currCell_corners = next_corner

        self.start, self.finish = map.start_point()
        return corners_path
    

    
    