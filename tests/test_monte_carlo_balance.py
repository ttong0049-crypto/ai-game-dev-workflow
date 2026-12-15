"""Tests for examples/monte_carlo_balance.py (stdlib unittest)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "examples"))

from monte_carlo_balance import Fighter, run_simulation  # noqa: E402


class MonteCarloBalanceTest(unittest.TestCase):
    def test_same_seed_is_deterministic(self):
        a = Fighter("a", hp=100, attack=14)
        b = Fighter("b", hp=100, attack=12)
        first = run_simulation(a, b, runs=200, seed=42)
        second = run_simulation(a, b, runs=200, seed=42)
        self.assertEqual(first, second)

    def test_win_rates_sum_to_one(self):
        a = Fighter("a", hp=100, attack=14)
        b = Fighter("b", hp=100, attack=12)
        result = run_simulation(a, b, runs=300, seed=1)
        total = (result["attacker_win_rate"] + result["defender_win_rate"]
                 + result["draw_rate"])
        self.assertAlmostEqual(total, 1.0)

    def test_overwhelming_attacker_wins_almost_always(self):
        a = Fighter("a", hp=500, attack=80)
        b = Fighter("b", hp=50, attack=5)
        result = run_simulation(a, b, runs=100, seed=3)
        self.assertGreater(result["attacker_win_rate"], 0.95)


if __name__ == "__main__":
    unittest.main()
