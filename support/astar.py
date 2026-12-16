"""A* search for the Dhaka Route Finder.

Graph format (shared with search.py):
    graph[place][neighbour] = (distance_km, time_min)
coords[place] = (lat, lon) is used for the straight-line heuristic.

Like BFS and UCS, astar() returns (path, cost, stats) where stats holds
the nodes expanded (and their order), the largest frontier size and
the run time in ms.
"""

import heapq
import itertools
import math
import time

from support.geo import haversine_km

COST_INDEX = {"distance": 0, "time": 1}


def max_speed_kmh(graph):
    """Highest speed (km/h) on any road in the graph."""
    return max((km / (mins / 60) for nbrs in graph.values() for km, mins in nbrs.values()), default=0)


def make_heuristic(graph, coords, goal, objective="distance"):
    """Return h(place): an optimistic estimate of the cost from place to goal.

    distance: straight-line km to the goal.
    time:     straight-line km driven at the highest speed found on any road,
              in minutes. Using the highest speed keeps the estimate admissible.
    """
    def straight(place):
        return haversine_km(coords[place], coords[goal])

    if objective == "distance":
        return straight
    speed = max_speed_kmh(graph)
    if speed == 0:
        return lambda place: 0
    return lambda place: straight(place) * (60 / speed)


def astar(graph, coords, start, goal, objective="distance", heuristic=None, weight=1.0):
    """Find the cheapest path from start to goal with A*.

    Expands the node with the smallest f(n) = g(n) + h(n). This is UCS on
    modified edge costs C(s1->s2) = C0(s1->s2) + h(s2) - h(s1).
    Pass heuristic=lambda p: 0 to get plain UCS behaviour.
    weight > 1 gives weighted A* (f = g + w*h): usually fewer expansions, but
    w*h can overestimate, so the route is no longer guaranteed optimal.
    """
    idx = COST_INDEX[objective]
    base_h = heuristic or make_heuristic(graph, coords, goal, objective)
    h = base_h if weight == 1.0 else (lambda place: weight * base_h(place))
    t0 = time.perf_counter()
    tie = itertools.count()  # breaks ties in insertion order
    frontier = [(h(start), next(tie), 0.0, start)]
    best_g = {start: 0.0}
    parent = {start: None}
    order = []  # places in the order they were expanded
    max_frontier = 1

    while frontier:
        _, _, g, node = heapq.heappop(frontier)
        if g > best_g[node]:
            continue  # outdated entry, a cheaper path was found later
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1], g, _stats(order, max_frontier, t0)
        order.append(node)
        for nbr, costs in graph[node].items():
            new_g = g + costs[idx]
            if new_g < best_g.get(nbr, math.inf):
                best_g[nbr] = new_g
                parent[nbr] = node
                heapq.heappush(frontier, (new_g + h(nbr), next(tie), new_g, nbr))
        max_frontier = max(max_frontier, len(frontier))

    return None, math.inf, _stats(order, max_frontier, t0)


def admissibility_violations(graph, coords, goal, objective="distance"):
    """List places where h(place) is larger than the true cost to goal.

    The true cost is found with A* using h = 0 (that is, UCS). An empty
    list means the heuristic is admissible for this goal.
    """
    h = make_heuristic(graph, coords, goal, objective)
    bad = []
    for place in graph:
        _, true_cost, _ = astar(graph, coords, place, goal, objective, heuristic=lambda p: 0)
        if h(place) > true_cost + 1e-9:
            bad.append((place, h(place), true_cost))
    return bad


def _stats(order, max_frontier, t0):
    return {
        "expanded": len(order),
        "expanded_order": order,
        "max_frontier": max_frontier,
        "time_ms": (time.perf_counter() - t0) * 1000,
    }
