import unittest
import sys
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
from Maps import Map

"""
Test cases for the Map class
"""
class TestMapClass(unittest.TestCase):

    """
    Initial setup before each test case
    """
    def setUp(self):
        self.map = Map()

    """
    Test to see if the map is initialized correctly
    """
    def test_initialization(self):
        self.assertIsNotNone(self.map.small_maze)
        self.assertIsNotNone(self.map.medium_maze)
        self.assertIsNotNone(self.map.large_maze)
        self.assertEqual(self.map.Line, 30)
        self.assertEqual(self.map.current_map, self.map.small_maze)

    """
    Test to see if the wall collision works
    """
    def test_wall_collision(self):
        self.assertTrue(self.map.wall_collision(0, 0))
        self.assertFalse(self.map.wall_collision(30, 30))

    """
    Test to see if the start and finish points are initialized correctly
    """
    def test_start_point(self):
        start, finish = self.map.start_point()
        self.assertIsNotNone(start)
        self.assertIsNotNone(finish)
        self.assertEqual(start, (1 * 30, 1 * 30))
        self.assertEqual(finish, (13 * 30, 13 * 30))

    """
    Test to see if the tile cost function is able to correctly identify the cost of tiles in the maze
    """
    def test_tile_cost(self):
        self.assertEqual(self.map.tile_cost(30, 60), 5)
        self.assertEqual(self.map.tile_cost(0, 0), 0)
        self.assertEqual(self.map.tile_cost(60, 30), 1)

    """
    Test to see if the map can be updated correctly.
    """
    def test_update_map(self):
        self.map.update_map(self.map.medium_maze)
        self.assertEqual(self.map.current_map, self.map.medium_maze)
        start, finish = self.map.start_point()
        self.assertIsNotNone(start)
        self.assertIsNotNone(finish)

    """
    Test to see if the map can identify the corners of the map
    """
    def test_find_corners(self):
        corners = self.map.find_corners()
        self.assertEqual(len(corners), 4)
        self.assertIn((0, 0), corners)

    """
    Test to see if the map can correctly identify the size of the map
    """
    def test_map_size(self):
        width, height = self.map.map_size()
        self.assertEqual(width, len(self.map.small_maze[0]) * self.map.Line)
        self.assertEqual(height, len(self.map.small_maze) * self.map.Line)

if __name__ == '__main__':
    unittest.main()