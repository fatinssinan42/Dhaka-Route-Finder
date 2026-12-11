"""Tests for A* on a five-place toy map (draft distances, solved by hand)."""

import unittest

from support.astar import admissibility_violations, astar, make_heuristic

# graph[place][neighbour] = (km, min)
TOY = {
    "G": {"M": (2.5, 14), "K": (5.5, 13)},
    "M": {"G": (2.5, 14), "F": (3.0, 12)},
    "F": {"M": (3.0, 12), "D": (2.2, 9)},
    "K": {"G": (5.5, 13), "D": (2.8, 11)},
    "D": {"F": (2.2, 9), "K": (2.8, 11)},
}
COORDS = {  # Gulshan 1, Mohakhali, Farmgate, Kawran Bazar, Dhanmondi 27
    "G": (23.781, 90.417),
    "M": (23.778, 90.400),
    "F": (23.758, 90.390),
    "K": (23.751, 90.393),
    "D": (23.756, 90.375),
}
ZERO = lambda place: 0  # noqa: E731


class AStarTest(unittest.TestCase):
    def test_shortest_route(self):
        path, cost, stats = astar(TOY, COORDS, "G", "D", "distance")
        self.assertEqual(path, ["G", "M", "F", "D"])
        self.assertAlmostEqual(cost, 7.7)
        self.assertEqual(stats["expanded"], 4)

    def test_expansion_order_is_recorded(self):
        _, _, stats = astar(TOY, COORDS, "G", "D", "distance")
        self.assertEqual(stats["expanded_order"][0], "G")
        self.assertEqual(len(stats["expanded_order"]), stats["expanded"])
        self.assertNotIn("D", stats["expanded_order"])  # the goal is reached, not expanded

    def test_fastest_route_differs(self):
        path, cost, _ = astar(TOY, COORDS, "G", "D", "time")
        self.assertEqual(path, ["G", "K", "D"])
        self.assertEqual(cost, 24)

    def test_start_is_goal(self):
        path, cost, stats = astar(TOY, COORDS, "F", "F")
        self.assertEqual(path, ["F"])
        self.assertEqual(cost, 0)
        self.assertEqual(stats["expanded"], 0)

    def test_unreachable_goal(self):
        graph = {**TOY, "X": {}}
        coords = {**COORDS, "X": (23.80, 90.40)}
        path, cost, _ = astar(graph, coords, "G", "X")
        self.assertIsNone(path)
        self.assertEqual(cost, float("inf"))

    def test_same_cost_as_ucs_and_never_more_expansions(self):
        for objective in ("distance", "time"):
            for start in TOY:
                for goal in TOY:
                    _, c1, s1 = astar(TOY, COORDS, start, goal, objective)
                    _, c0, s0 = astar(TOY, COORDS, start, goal, objective, heuristic=ZERO)
                    self.assertAlmostEqual(c1, c0)
                    self.assertLessEqual(s1["expanded"], s0["expanded"])

    def test_heuristic_is_admissible(self):
        for objective in ("distance", "time"):
            for goal in TOY:
                self.assertEqual(admissibility_violations(TOY, COORDS, goal, objective), [])

    def test_weight_one_is_plain_astar(self):
        self.assertEqual(astar(TOY, COORDS, "G", "D", weight=1.0)[:2], astar(TOY, COORDS, "G", "D")[:2])

    def test_heavy_weight_can_lose_optimality(self):
        # A heavier heuristic chooses a shorter-to-the-goal but longer road route.
        heavy_path, heavy_cost, _ = astar(TOY, COORDS, "G", "D", "distance", weight=3)
        self.assertEqual(heavy_path, ["G", "K", "D"])
        self.assertAlmostEqual(heavy_cost, 8.3)
        self.assertGreater(heavy_cost, astar(TOY, COORDS, "G", "D")[1])

    def test_heuristic_is_zero_at_goal(self):
        h = make_heuristic(TOY, COORDS, "D", "time")
        self.assertEqual(h("D"), 0)


if __name__ == "__main__":
    unittest.main()
