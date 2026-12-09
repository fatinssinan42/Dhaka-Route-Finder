"""Tests for re-planning when road costs change, on the toy map from Week 1."""

import unittest

from support.replan import describe, replan

# graph[place][neighbour] = (km, min)
TOY = {
    "G": {"M": (2.5, 14), "K": (5.5, 13)},
    "M": {"G": (2.5, 14), "F": (3.0, 12)},
    "F": {"M": (3.0, 12), "D": (2.2, 9)},
    "K": {"G": (5.5, 13), "D": (2.8, 11)},
    "D": {"F": (2.2, 9), "K": (2.8, 11)},
}


def jam(graph, a, b, factor):
    g = {p: dict(n) for p, n in graph.items()}
    km, mins = g[a][b]
    g[a][b] = g[b][a] = (km, mins * factor)
    return g


class ReplanTest(unittest.TestCase):
    def test_jam_on_fast_route_switches_route(self):
        result = replan(TOY, jam(TOY, "G", "K", 3), "G", "D", "time")
        self.assertEqual(result["old_path"], ["G", "K", "D"])
        self.assertEqual(result["old_cost"], 24)
        self.assertEqual(result["old_cost_now"], 50)
        self.assertEqual(result["new_path"], ["G", "M", "F", "D"])
        self.assertEqual(result["new_cost"], 35)
        self.assertTrue(result["changed"])
        self.assertEqual(result["saving"], 15)
        self.assertIn("Switch to G -> M -> F -> D", describe(result))

    def test_small_jam_keeps_route(self):
        result = replan(TOY, jam(TOY, "G", "K", 1.5), "G", "D", "time")
        self.assertFalse(result["changed"])
        self.assertIn("Keep the usual route", describe(result))

    def test_jam_off_the_route_changes_nothing(self):
        result = replan(TOY, jam(TOY, "M", "F", 5), "G", "D", "time")
        self.assertEqual(result["old_cost_now"], result["old_cost"])
        self.assertFalse(result["changed"])


class ExpandedOrderTest(unittest.TestCase):
    def test_ucs_records_expansion_order(self):
        from support.search import ucs

        _, _, stats = ucs(TOY, "G", "D")
        self.assertEqual(stats["expanded_order"], ["G", "M", "K", "F"])  # the Week 1 hand trace
        self.assertEqual(stats["expanded"], len(stats["expanded_order"]))


if __name__ == "__main__":
    unittest.main()
