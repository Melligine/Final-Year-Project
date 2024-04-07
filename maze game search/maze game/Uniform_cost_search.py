from Maps import Map
from player import Player
import heapq

player = Player(map)
map = Map()
Line = 30

class Uniform_Cost_Search:
    def __init__(self):
        self.start = None
        self.finish = None

    def uniform_cost_Search(self, map):
        self.map = map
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
                        total_cost = cost + int(map.tile_cost(childCell[0], childCell[1]))
                        heap.append((total_cost, childCell))
                        explored.add(childCell)
                        parents[childCell] = total_cost, currCell
            
        self.start, self.finish = map.start_point()