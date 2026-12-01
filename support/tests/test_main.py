"""Tests for the main program: running all algorithms and the printed report."""

import contextlib
import io
import unittest

import main


class MainTest(unittest.TestCase):
    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main.main(list(argv))
        return out.getvalue()

    def test_shortest_route_report(self):
        text = self.run_main("--start", "Gulshan 1", "--goal", "Dhanmondi 27")
        self.assertIn("Gulshan 1 -> Dhanmondi 27 (shortest route)", text)
        self.assertIn("Total: 7.7 km", text)

    def test_fastest_route_report(self):
        text = self.run_main("--start", "Gulshan 1", "--goal", "Dhanmondi 27", "--objective", "time")
        self.assertIn("via Hatirjheel Road", text)

    def test_solve_gives_same_cost_for_ucs_and_astar(self):
        graph, coords = main.load_map()
        for objective in ("distance", "time"):
            results = {r["name"]: r for r in main.solve(graph, coords, "Uttara", "Motijheel", objective)}
            self.assertAlmostEqual(results["ucs"]["cost"], results["astar"]["cost"])
            self.assertGreaterEqual(results["bfs"]["cost"], results["ucs"]["cost"])

    def test_single_algorithm(self):
        text = self.run_main("--start", "Banani", "--goal", "Shahbag", "--algorithm", "astar")
        self.assertIn("A*", text)
        self.assertNotIn("BFS", text)

    def test_list_places(self):
        lines = self.run_main("--list").splitlines()
        self.assertEqual(len(lines), 18)
        self.assertIn("Bashundhara R/A", lines)

    def test_unknown_place_is_rejected(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_main("--start", "Narnia", "--goal", "Banani")


if __name__ == "__main__":
    unittest.main()
