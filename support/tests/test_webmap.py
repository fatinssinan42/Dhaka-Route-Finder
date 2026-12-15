"""Tests for the web map data: every stored route must agree with the search functions."""

import json
import tempfile
import unittest
from pathlib import Path

from support.graph import load_map, load_road_info, load_traffic
from support.search import ucs
from support.webmap import build_data, selection_hash, write_html

TOY = {
    "Gulshan 1": {"Mohakhali": (2.4, 14), "Kawran Bazar": (6.0, 14)},
    "Mohakhali": {"Gulshan 1": (2.4, 14), "Farmgate": (3.2, 13)},
    "Farmgate": {"Mohakhali": (3.2, 13), "Dhanmondi 27": (2.1, 9), "Kawran Bazar": (1.0, 5)},
    "Kawran Bazar": {"Gulshan 1": (6.0, 14), "Farmgate": (1.0, 5), "Dhanmondi 27": (2.6, 11)},
    "Dhanmondi 27": {"Farmgate": (2.1, 9), "Kawran Bazar": (2.6, 11)},
}
COORDS = {"Gulshan 1": (23.781, 90.417), "Mohakhali": (23.778, 90.400), "Farmgate": (23.758, 90.390),
          "Kawran Bazar": (23.751, 90.393), "Dhanmondi 27": (23.756, 90.375)}
JAM = {"jam": {frozenset(("Gulshan 1", "Kawran Bazar")): 3.0}}


def page_data(html):
    """Read the embedded JSON back out of the page."""
    start = html.index("const DATA = ") + len("const DATA = ")
    return json.loads(html[start:html.index(";\n", start)])


class BuildDataTest(unittest.TestCase):
    def setUp(self):
        self.data = build_data(TOY, COORDS, {}, JAM)

    def test_every_pair_objective_and_scenario_is_stored(self):
        n = len(TOY)
        self.assertEqual(set(self.data["results"]), {"none", "jam"})
        for scenario in self.data["results"].values():
            for objective in ("distance", "time"):
                self.assertEqual(len(scenario[objective]), n * (n - 1))

    def test_each_road_is_stored_once(self):
        self.assertEqual(len(self.data["roads"]), sum(len(v) for v in TOY.values()) // 2)

    def test_stored_route_matches_ucs(self):
        places = self.data["places"]
        key = f"{places.index('Gulshan 1')}-{places.index('Dhanmondi 27')}"
        for objective in ("distance", "time"):
            path, cost, _ = ucs(TOY, "Gulshan 1", "Dhanmondi 27", objective)
            stored_path, stored_cost, expanded, _, order = self.data["results"]["none"][objective][key]["ucs"]
            self.assertEqual([places[i] for i in stored_path], path)
            self.assertAlmostEqual(stored_cost, cost)
            self.assertEqual(expanded, len(order))

    def test_traffic_changes_the_fastest_route(self):
        places = self.data["places"]
        key = f"{places.index('Gulshan 1')}-{places.index('Dhanmondi 27')}"
        normal = self.data["results"]["none"]["time"][key]["astar"]
        jammed = self.data["results"]["jam"]["time"][key]["astar"]
        self.assertEqual(normal[1], 25)          # via Kawran Bazar
        self.assertEqual(jammed[1], 36)          # Hatirjheel jammed: via Mohakhali and Farmgate
        self.assertIn(places.index("Mohakhali"), jammed[0])


class FullMapTest(unittest.TestCase):
    def test_astar_and_ucs_agree_on_the_whole_map(self):
        graph, coords = load_map()
        data = build_data(graph, coords, load_road_info(), load_traffic())
        for scenario in data["results"].values():
            for table in scenario.values():
                for entry in table.values():
                    self.assertAlmostEqual(entry["astar"][1], entry["ucs"][1])
                    self.assertGreaterEqual(entry["bfs"][1] + 1e-9, entry["ucs"][1])
                    self.assertLessEqual(entry["astar"][2], entry["ucs"][2])


class WriteHtmlTest(unittest.TestCase):
    def test_page_has_the_data_and_no_placeholder(self):
        data = build_data(TOY, COORDS, {}, JAM)
        with tempfile.TemporaryDirectory() as d:
            out = write_html(data, Path(d) / "map.html")
            html = out.read_text(encoding="utf-8")
        self.assertNotIn("/*DATA*/null", html)
        self.assertEqual(page_data(html)["places"], data["places"])

    def test_selection_hash_keeps_place_names(self):
        h = selection_hash("Gulshan 1", "Bashundhara R/A", "time", "hatirjheel_jam")
        self.assertEqual(h, "#from=Gulshan%201&to=Bashundhara%20R%2FA&obj=time&traffic=hatirjheel_jam")


if __name__ == "__main__":
    unittest.main()
