"""Tests for turning a route into directions."""

import unittest

from support.directions import format_directions, route_steps

GRAPH = {
    "Uttara": {"Airport": (5.0, 12)},
    "Airport": {"Uttara": (5.0, 12), "Banani": (8.0, 18)},
    "Banani": {"Airport": (8.0, 18), "Mohakhali": (2.5, 10)},
    "Mohakhali": {"Banani": (2.5, 10)},
}
INFO = {
    frozenset(("Uttara", "Airport")): {"road": "Airport Road", "type": "highway"},
    frozenset(("Airport", "Banani")): {"road": "Airport Road", "type": "highway"},
    frozenset(("Banani", "Mohakhali")): {"road": "Kamal Ataturk Avenue", "type": "main"},
}


class DirectionsTest(unittest.TestCase):
    def test_same_road_is_merged(self):
        steps = route_steps(GRAPH, ["Uttara", "Airport", "Banani", "Mohakhali"], INFO)
        self.assertEqual(len(steps), 2)
        self.assertEqual(steps[0], {"from": "Uttara", "to": "Banani", "km": 13.0, "min": 30, "road": "Airport Road"})

    def test_totals_match_the_route(self):
        steps = route_steps(GRAPH, ["Uttara", "Airport", "Banani", "Mohakhali"], INFO)
        self.assertEqual(format_directions(steps)[-1], "Total: 15.5 km, about 40 min")

    def test_without_road_names(self):
        steps = route_steps(GRAPH, ["Uttara", "Airport", "Banani"])
        self.assertEqual(len(steps), 2)
        self.assertNotIn("via", format_directions(steps)[0])

    def test_start_is_goal(self):
        self.assertEqual(format_directions(route_steps(GRAPH, ["Banani"])), ["You are already there."])


if __name__ == "__main__":
    unittest.main()
