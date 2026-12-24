"""Tests for rps.py (Rock Paper Scissors). Put this file next to rps.py and run:
    python -m unittest -v test_rps"""
import builtins
import collections
import contextlib
import io
import unittest
from unittest import mock

import rps

RESULTS = {("rock", "rock"): "draw", ("rock", "paper"): "computer", ("rock", "scissors"): "player",
           ("paper", "rock"): "player", ("paper", "paper"): "draw", ("paper", "scissors"): "computer",
           ("scissors", "rock"): "computer", ("scissors", "paper"): "player", ("scissors", "scissors"): "draw"}


def run_match(answers, computer):
    """Plays rps.play_match() with typed answers while the computer always plays `computer`."""
    answers = list(answers)

    def fake_input(prompt=""):
        if not answers:
            raise AssertionError("the match asked for more input than expected")
        return answers.pop(0)

    out = io.StringIO()
    with mock.patch.object(builtins, "input", fake_input), mock.patch.object(rps, "computer_move", lambda: computer), \
            contextlib.redirect_stdout(out):
        winner = rps.play_match()
    return winner, answers


class TestRules(unittest.TestCase):
    def test_all_nine_combinations(self):
        for (player, computer), want in RESULTS.items():
            with self.subTest(player=player, computer=computer):
                self.assertEqual(rps.decide(player, computer), want)

    def test_beats_table(self):
        self.assertEqual(set(rps.BEATS), set(rps.MOVES), "BEATS needs one entry for each move")
        for move in rps.MOVES:
            self.assertEqual(rps.BEATS[rps.BEATS[rps.BEATS[move]]], move, "each move beats exactly one other move")


class TestInput(unittest.TestCase):
    def test_accepted(self):
        for text, want in [("r", "rock"), ("R", "rock"), ("rock", "rock"), (" Rock ", "rock"), ("p", "paper"), ("PAPER", "paper"),
                           ("s", "scissors"), ("Scissors", "scissors")]:
            with self.subTest(text=text):
                self.assertEqual(rps.normalize(text), want)

    def test_refused(self):
        for text in ["", " ", "x", "rocks", "sc", "1", "rock paper"]:
            with self.subTest(text=text):
                self.assertIsNone(rps.normalize(text))


class TestComputer(unittest.TestCase):
    def test_moves_are_fair(self):
        counts = collections.Counter(rps.computer_move() for _ in range(6000))
        self.assertEqual(set(counts), set(rps.MOVES), "the computer must be able to play every move")
        for move in rps.MOVES:
            self.assertTrue(1700 <= counts[move] <= 2300, f"{move} came {counts[move]} times out of 6000; about 2000 is fair")


class TestMatch(unittest.TestCase):
    def test_player_wins_best_of_5(self):
        winner, left = run_match(["x", "paper", "rock", "paper", "scissors", "paper"], "rock")
        self.assertEqual(winner, "player")
        self.assertEqual(left, [], "the match should end as soon as someone has 3 wins")

    def test_computer_wins(self):
        winner, left = run_match(["scissors", "s", "SCISSORS"], "rock")
        self.assertEqual(winner, "computer")
        self.assertEqual(left, [])

    def test_draws_do_not_count(self):
        winner, left = run_match(["rock"] * 4 + ["paper"] * 3, "rock")
        self.assertEqual(winner, "player")
        self.assertEqual(left, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
