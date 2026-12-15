"""Tests for the charts, written to a temporary folder."""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import charts

SUMMARY = [{"traffic": t, "objective": o, "algorithm": a, "cost": "10", "expanded": e, "time_ms": "0.01"}
           for t in ("none", "office_rush", "hatirjheel_jam", "old_dhaka_rush")
           for o in ("distance", "time") for a, e in (("bfs", "5"), ("ucs", "9"), ("astar", "4"))]


class ChartsTest(unittest.TestCase):
    def test_grouped_bars_and_traffic_chart_are_saved(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(charts, "FIGURES", Path(d)):
            bars = charts.grouped_bars(SUMMARY, "expanded", "Nodes", "Test", "bars.png")
            traffic = charts.traffic_impact(SUMMARY, "traffic.png")
            self.assertTrue(bars.exists() and traffic.exists())

    def test_every_algorithm_has_its_own_colour(self):
        self.assertEqual(len(set(charts.COLOURS.values())), 3)
        self.assertEqual(set(charts.COLOURS), set(charts.ORDER))


if __name__ == "__main__":
    unittest.main()
