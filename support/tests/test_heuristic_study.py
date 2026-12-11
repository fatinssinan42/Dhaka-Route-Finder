"""Tests for the heuristic study on the real map."""

import unittest

from support.graph import load_map
from support.heuristic_study import study


class HeuristicStudyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        graph, coords = load_map()
        cls.rows = {(r["objective"], r["weight"]): r for r in study(graph, coords, weights=(0, 1, 3))}

    def test_admissible_weights_are_always_optimal(self):
        for objective in ("distance", "time"):
            for w in (0, 1):
                self.assertEqual(self.rows[(objective, w)]["optimal_pct"], 100.0)

    def test_heuristic_reduces_expansions(self):
        for objective in ("distance", "time"):
            self.assertLess(self.rows[(objective, 1)]["avg_expanded"], self.rows[(objective, 0)]["avg_expanded"])
            self.assertLess(self.rows[(objective, 3)]["avg_expanded"], self.rows[(objective, 1)]["avg_expanded"])

    def test_heavy_weight_loses_optimality(self):
        for objective in ("distance", "time"):
            self.assertLess(self.rows[(objective, 3)]["optimal_pct"], 100.0)


if __name__ == "__main__":
    unittest.main()
