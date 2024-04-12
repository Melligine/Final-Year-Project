import unittest
from unittest.mock import MagicMock
import sys
import pygame
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
from reflexAgentPlayer import PlayerReflexAgent

pygame.init()
pygame.display.set_mode((1, 1))

"""
Test cases for the PlayerReflexAgent class
"""
class TestPlayerReflexAgent(unittest.TestCase):
    """
    Initial setup before each test case
    """
    def setUp(self):
        self.map = MagicMock()
        self.player_agent = PlayerReflexAgent(self.map)

    """
    Test for correct initialization of the PlayerReflexAgent.
    """
    def test_initialization(self):
        self.assertEqual(self.player_agent.rect.center, (50, 50))
        self.assertEqual(len(self.player_agent.visited), 0)

    """
    Check that valid_moves returns correct possible moves.
    """
    def test_valid_moves(self):
        self.map.wall_collision.return_value = False
        opponents = [MagicMock(rect=pygame.Rect(80, 50, 15, 15))]
        
        valid_moves = self.player_agent.valid_moves(opponents)
        self.assertIn((-30, 0), valid_moves)
        self.assertNotIn((30, 0), valid_moves)

    """
    Ensure that the agent avoids opponents and prefers unvisited tiles.
    """
    def test_reflex_avoid_opponents(self):
        self.map.wall_collision.return_value = False
        opponents = [MagicMock(rect=pygame.Rect(80, 50, 15, 15))]
        initial_tile = len(self.player_agent.visited)
        self.player_agent.reflex_avoid(opponents)
        self.assertTrue(len(self.player_agent.visited) > initial_tile)

if __name__ == '__main__':
    unittest.main()