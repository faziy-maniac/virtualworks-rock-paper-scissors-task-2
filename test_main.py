"""Tests for invalid input, draws, and the rematch prompt."""

import builtins
import collections
import contextlib
import io
import unittest
from unittest import mock

import rps


class TestMatchAndMenu(unittest.TestCase):
    def test_invalid_move_does_not_add_a_round_and_draws_do_not_score(self):
        answers = iter(["x", "rock", "paper", "scissors", "rock", "paper", "rock", "n"])
        computer_moves = iter(["scissors", "rock", "scissors", "paper", "scissors", "scissors"])
        output = io.StringIO()
        with mock.patch.object(builtins, "input", side_effect=lambda prompt="": next(answers)), \
                mock.patch.object(rps, "computer_move", side_effect=lambda: next(computer_moves)) as move, \
                contextlib.redirect_stdout(output):
            winner = rps.play_match()
        self.assertEqual(winner, "player")
        self.assertEqual(move.call_count, 6)
        self.assertIn("Draws are played again.", output.getvalue())
        self.assertIn("Round result: Draw.", output.getvalue())
        self.assertIn("Score: you 3 - 2 computer", output.getvalue())

    def test_rematch_prompt_retries_invalid_answers(self):
        answers = iter(["nonsense", "n"])
        output = io.StringIO()
        with mock.patch.object(builtins, "input", side_effect=lambda prompt="": next(answers)), \
                mock.patch.object(rps, "play_match", return_value="computer"), \
                contextlib.redirect_stdout(output):
            self.assertEqual(rps.main(), 0)
        self.assertIn("Please answer y or n.", output.getvalue())
        self.assertIn("The computer wins the match.", output.getvalue())
        self.assertIn("Thanks for playing!", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
