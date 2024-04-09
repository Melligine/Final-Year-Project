import unittest
import sys
import pygame
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
from Maps import Map
from opponent import Opponent

pygame.init()
pygame.display.set_mode((1, 1))

"""
A mock player class for testing
"""
class MockPlayer:
    """
    initialize a mock player
    """
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 15, 15)

"""
Test cases for the Opponent class
"""
class TestOpponent(unittest.TestCase):
    """
    Initial setup before each test case
    """
    def setUp(self):
        self.map = Map()
        self.opponent = Opponent(self.map)

    """
    Test the opponent starts at the correct starting position
    """
    def test_opponent_initial_position(self):
        self.assertEqual(self.opponent.rect.center, (345, 285))

    """
    Test that the random opponent stays within the map bounds
    """
    def test_update_random_movement_within_bounds(self):
        player = MockPlayer(100, 100)
        map_width, map_height = self.map.map_size()
        for _ in range(100):
            self.opponent.update_random(player)
            self.assertTrue(0 <= self.opponent.rect.left < map_width)
            self.assertTrue(0 <= self.opponent.rect.top < map_height)
            self.assertTrue(self.opponent.rect.right <= map_width)
            self.assertTrue(self.opponent.rect.bottom <= map_height)

    """
    Test that target opponent moves closer to the target player
    """
    def test_update_target_approaches_player(self):
        players = [MockPlayer(100, 100)]
        initial_distance = self.euclidean_heuristic_function(self.opponent.rect.center, players[0].rect.center)
        self.opponent.update_target(players)
        new_distance = self.euclidean_heuristic_function(self.opponent.rect.center, players[0].rect.center)
        self.assertTrue(new_distance <= initial_distance)

    """
    Calculates the euclidean heuristic value of the current cell.
    """
    def euclidean_heuristic_function(self, currCell, currCell2):
        x = currCell[0] - currCell2[0]
        y = currCell[1] - currCell2[1]
        return ((x ** 2) + (y ** 2)) ** 0.5

if __name__ == '__main__':
    unittest.main()