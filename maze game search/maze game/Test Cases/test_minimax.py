import sys
sys.path.append(r'F:\FINAL YEAR PROJECT\PROJECT\maze game search\maze game')
import unittest
from unittest.mock import MagicMock
from minimax_Search_Agent import MinimaxSearchAgent

"""
Test cases for the MinimaxSearchAgent class
"""
class TestMinimaxSearchAgent(unittest.TestCase):
    """
    Initial setup before each test case
    """
    def setUp(self):
        self.map = MagicMock()
        self.agent = MinimaxSearchAgent(self.map)
        self.player_pos = (50, 50)
        self.opponent_pos = (345, 285)
        self.finish_pos = (390, 390)

    """
    Tests if the evaluation function returns the correct score.
    """
    def test_evaluation_function(self):
        score = self.agent.evaluation_function(self.player_pos, self.opponent_pos, self.finish_pos)
        self.assertIsInstance(score, float)

    """
    Tests game over function.
    """
    def test_game_over(self):
        self.assertTrue(self.agent.game_over(self.finish_pos, self.finish_pos))
        self.assertFalse(self.agent.game_over(self.player_pos, self.finish_pos))

    """
    Tests if the correct successor positions are created.
    """
    def test_get_successor(self):
        self.map.wall_collision.return_value = False
        successors = self.agent.get_successor(self.player_pos)
        self.assertIn((50, 20), successors)

    """
    Tests minimax algorithm's decision-making.
    """
    def test_minimax_decision(self):
        self.map.wall_collision.return_value = False
        _, move = self.agent.minimax(self.player_pos, self.opponent_pos, self.finish_pos, 2, True)
        self.assertIsNotNone(move)

    """
    Tests alpha-beta pruning algorithm's decision-making.
    """
    def test_alpha_beta_pruning_decision(self):
        self.map.wall_collision.return_value = False
        _, move = self.agent.alpha_beta_pruning(self.player_pos, self.opponent_pos, self.finish_pos, 2, True, float('-inf'), float('inf'))
        self.assertIsNotNone(move)

    """
    Tests expectimax algorithm's decision-making.
    """
    def test_expectimax_decision(self):
        self.map.wall_collision.return_value = False
        _, move = self.agent.expectimax(self.player_pos, self.opponent_pos, self.finish_pos, 2, True)
        self.assertIsNotNone(move)

if __name__ == '__main__':
    unittest.main()