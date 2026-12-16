"""Tests for the main program: running all algorithms and the printed report."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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

    def test_traffic_reroutes_and_explains(self):
        text = self.run_main("--start", "Gulshan 1", "--goal", "Dhanmondi 27", "--objective", "time",
                             "--traffic", "hatirjheel_jam")
        self.assertIn("traffic: hatirjheel_jam", text)
        self.assertIn("Switch to Gulshan 1 -> Mohakhali -> Farmgate -> Dhanmondi 27", text)

    def test_avoided_places_are_not_used(self):
        text = self.run_main("--start", "Uttara", "--goal", "Motijheel", "--avoid", "Banani", "Gulshan 1")
        directions = text.split("Best route")[1]
        self.assertNotIn("Banani", directions)
        self.assertNotIn("Gulshan 1", directions)

    def test_cannot_avoid_the_destination(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_main("--start", "Uttara", "--goal", "Motijheel", "--avoid", "Motijheel")

    def test_plot_with_no_route_after_avoiding_places(self):
        graph, _ = main.load_map()
        avoid = [p for p in graph if p not in {"Uttara", "Motijheel"}]
        text = self.run_main("--start", "Uttara", "--goal", "Motijheel", "--objective", "time",
                             "--plot", "--avoid", *avoid)
        self.assertIn("No route exists", text)
        self.assertIn("No route to plot.", text)

    def test_web_option_writes_the_map_and_opens_the_route(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(main, "WEB_MAP", Path(d) / "map.html"), \
                mock.patch("webbrowser.open") as opened:
            text = self.run_main("--start", "Gulshan 1", "--goal", "Dhanmondi 27", "--objective", "time", "--web")
            self.assertTrue((Path(d) / "map.html").exists())
        self.assertIn("Web map saved to", text)
        url = opened.call_args[0][0]
        self.assertTrue(url.startswith("file:"))
        self.assertTrue(url.endswith("#from=Gulshan%201&to=Dhanmondi%2027&obj=time&traffic=none"))

    def test_unknown_place_is_rejected(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_main("--start", "Narnia", "--goal", "Banani")


if __name__ == "__main__":
    unittest.main()
