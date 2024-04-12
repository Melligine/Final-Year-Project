import sys
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
import unittest
from unittest.mock import MagicMock
from Uniform_cost_search import Uniform_Cost_Search

"""
Test cases for the Uniform Cost Search algorithm
"""
class TestUniformCostSearch(unittest.TestCase):
    """
    Initial setup before each test case
    """
    def setUp(self):
        self.uniform_cost_search = Uniform_Cost_Search()
        self.map = MagicMock()
        self.uniform_cost_search.start = (0, 0)
        self.uniform_cost_search.finish = (2, 2)

    """
    Test that the algorithm finds the lowest cost path
    """
    def test_find_lowest_cost_path(self):
        self.map.wall_collision.return_value = False
        self.map.tile_cost.side_effect = lambda x, y: 1
        self.map.start_point.return_value = self.uniform_cost_search.start, self.uniform_cost_search.finish
        expected_path = [(0, 1), (0, 2), (1, 2), (2, 2)]
        path = self.uniform_cost_search.uniform_cost_Search(self.map)
        self.assertEqual(path, expected_path)

    """
    Test that the algorithm returns an empty path when start and finish are the same
    """
    def test_path_to_same_point(self):
        self.uniform_cost_search.finish = self.uniform_cost_search.start
        path = self.uniform_cost_search.uniform_cost_Search(self.map)
        self.assertEqual(path, [])

    """
    Test that the algorithm behaves correctly when no path exists
    """
    def test_no_path_exists(self):
        self.map.wall_collision.return_value = True
        self.map.start_point.return_value = (self.uniform_cost_search.start, self.uniform_cost_search.finish)
        path = self.uniform_cost_search.uniform_cost_Search(self.map)
        self.assertEqual(path, [])

if __name__ == '__main__':
    unittest.main()