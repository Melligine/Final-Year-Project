import unittest
import sys
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
from Maps import Map
from DFS_search import DFS_Search

"""
Test cases for the DFS search algorithm
"""
class TestDFS(unittest.TestCase):
    """
    Initial setup before each test case
    """
    def setUp(self):
        self.map = Map()
        self.dfs = DFS_Search()
        self.map.update_map(self.map.small_maze)
        self.start, self.finish = self.map.start_point()
        self.dfs.start = self.start
        self.dfs.finish = self.finish

    """
    Test to see if the start and finish points are initialized correctly.
    """
    def test_initialization(self):
        self.assertTrue(self.dfs.start)
        self.assertTrue(self.dfs.finish)

    """
    Test to see if the DFS algorithm can find a path from the start to the finish.
    """
    def test_dfs_search(self):
        self.map.update_map(self.map.small_maze)
        path = self.dfs.dfs_Search(self.map)
        self.assertIsInstance(path, list)
        self.assertNotEqual(len(path), 0)
        
    """
    Test to see if the DFS algorithm can find the optimal path from the start to the finish.
    """
    def test_dfs_optimal_search(self):
        self.map.update_map(self.map.small_maze)
        optimal_path = self.dfs.dfs_Optimal_Search(self.map)
        self.assertIsInstance(optimal_path, list)
        self.assertNotEqual(len(optimal_path), 0)

    """
    Test to see if the DFS algorithm is able to adapt to there not being a path from the start to finish.
    """
    def test_no_path_scenario(self):
        self.dfs.start = (0, 0)
        self.dfs.finish = (0, 0)
        self.map.update_map(self.map.small_maze)
        path = self.dfs.dfs_Search(self.map)
        self.assertEqual(len(path), 0)

    """
    Test to see if the DFS algorithm can handle collisions with the maze walls.
    """        
    def test_collision_handling(self):
        self.map.update_map(self.map.small_maze)
        path = self.dfs.dfs_Search(self.map)
        for point in path:
            self.assertFalse(self.map.wall_collision(point[0], point[1]))

    """
    Test to see if the DFS algorithm can identify the start and finish points of the maze.
    """
    def test_start_and_finish_points_identification(self):
        self.map.update_map(self.map.small_maze)
        start, finish = self.map.start_point()
        self.assertEqual(start, (30, 30))
        self.assertEqual(finish, (390, 390))

if __name__ == '__main__':
    unittest.main()