import unittest
import sys
import pygame
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
from Maps import Map
from player import Player

pygame.display.set_mode((1, 1))

"""
Mock class to simulate the opponent
"""
class MockOpponent:
    """
    initialise the opponent
    """
    def __init__(self):
        self.rect = pygame.Rect(0, 0, 10, 10)

"""
Test cases for the player class
"""
class TestPlayer(unittest.TestCase):
    """
    Initial setup before each test case
    """
    def setUp(self):
        self.map = Map()
        self.player = Player(self.map)
        self.opponent = MockOpponent()
        self.mock_keys = {pygame.K_w: False, pygame.K_s: False, pygame.K_a: False, pygame.K_d: False}

    """
    Test to see if the player starts at the correct initial starting location.
    """
    def test_initial_position(self):
        self.assertEqual(self.player.rect.center, (50, 50))

    """
    Test to see if the player will move a certain direction when key is pressed
    """
    def test_move_up(self):
        self.mock_keys[pygame.K_w] = True
        self.player.update(self.mock_keys, self.opponent)
        self.assertEqual(self.player.rect.centery, 49)

    """
    Test to see if wall collision works by moving player down into a wall
    """
    def test_move_down_collision(self):
        self.player.rect.center = (60, 30)
        self.mock_keys[pygame.K_s] = True
        self.player.update(self.mock_keys, self.opponent)
        self.assertEqual(self.player.rect.centery, 30)

    """
    Test to see if player's map and position gets updated.
    """
    def test_update_map(self):
        new_map = Map()
        new_map.start = (200, 200)
        self.player.update_map(new_map)
        self.assertIs(self.player.map, new_map)
        self.assertEqual(self.player.rect.center, (200 + new_map.Line // 2, 200 + new_map.Line // 2))

if __name__ == '__main__':
    unittest.main()