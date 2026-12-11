"""Cross-check our UCS and A* against networkx's Dijkstra on the real map.

networkx is an independent, widely used implementation, so if every
route cost matches for every pair of places and both objectives, this
gives an independent check on the normal and traffic maps.
"""

import unittest

import networkx as nx

from support.astar import astar
from support.graph import apply_traffic, load_map, load_traffic
from support.search import ucs

COST_INDEX = {"distance": 0, "time": 1}


def to_networkx(graph, objective):
    g = nx.Graph()
    for a, nbrs in graph.items():
        for b, costs in nbrs.items():
            g.add_edge(a, b, weight=costs[COST_INDEX[objective]])
    return g


class CrossCheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph, cls.coords = load_map()
        cls.maps = {"normal": cls.graph}
        for name, factors in load_traffic().items():
            cls.maps[name] = apply_traffic(cls.graph, factors)

    def test_costs_match_networkx_for_all_pairs(self):
        for name, graph in self.maps.items():
            for objective in ("distance", "time"):
                lengths = dict(nx.all_pairs_dijkstra_path_length(to_networkx(graph, objective)))
                for start in graph:
                    for goal in graph:
                        with self.subTest(map=name, objective=objective, start=start, goal=goal):
                            expected = lengths[start][goal]
                            self.assertAlmostEqual(ucs(graph, start, goal, objective)[1], expected)
                            self.assertAlmostEqual(astar(graph, self.coords, start, goal, objective)[1], expected)

    def test_astar_never_expands_more_than_ucs(self):
        for objective in ("distance", "time"):
            for start in self.graph:
                for goal in self.graph:
                    a = astar(self.graph, self.coords, start, goal, objective)[2]["expanded"]
                    u = ucs(self.graph, start, goal, objective)[2]["expanded"]
                    self.assertLessEqual(a, u, f"{start} -> {goal} ({objective})")


if __name__ == "__main__":
    unittest.main()
