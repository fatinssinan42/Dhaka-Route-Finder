"""Tests for the experiment runner, on a small toy map."""

import tempfile
import unittest
from pathlib import Path

from support.experiments import COLUMNS, load_csv, run_all_pairs, save_csv, summarize

TOY = {
    "G": {"M": (2.5, 14), "K": (5.5, 13)},
    "M": {"G": (2.5, 14), "F": (3.0, 12)},
    "F": {"M": (3.0, 12), "D": (2.2, 9)},
    "K": {"G": (5.5, 13), "D": (2.8, 11)},
    "D": {"F": (2.2, 9), "K": (2.8, 11)},
}
COORDS = {"G": (23.781, 90.417), "M": (23.778, 90.400), "F": (23.758, 90.390),
          "K": (23.751, 90.393), "D": (23.756, 90.375)}


class ExperimentsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = run_all_pairs(TOY, COORDS, repeats=2)

    def test_one_row_per_algorithm_objective_and_pair(self):
        self.assertEqual(len(self.rows), 3 * 2 * 5 * 4)
        self.assertEqual(set(self.rows[0]), set(COLUMNS))

    def test_ucs_and_astar_agree_and_bfs_is_never_cheaper(self):
        cost = {(r["algorithm"], r["objective"], r["start"], r["goal"]): r["cost"] for r in self.rows}
        for (alg, obj, s, g), c in cost.items():
            if alg == "astar":
                self.assertAlmostEqual(c, cost[("ucs", obj, s, g)])
            if alg == "bfs":
                self.assertGreaterEqual(c, cost[("ucs", obj, s, g)])

    def test_summary_averages(self):
        summary = summarize(self.rows)
        self.assertEqual(len(summary), 6)
        bfs = next(s for s in summary if s["algorithm"] == "bfs" and s["objective"] == "distance")
        self.assertEqual(bfs["pairs"], 20)

    def test_csv_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "results.csv"
            save_csv(self.rows, path, COLUMNS)
            back = load_csv(path)
        self.assertEqual(len(back), len(self.rows))
        self.assertEqual(back[0]["algorithm"], self.rows[0]["algorithm"])


if __name__ == "__main__":
    unittest.main()
