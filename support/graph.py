"""Load the Dhaka map from data/ and check it for errors.

    places.csv: name, lat, lon
    roads.csv:  from, to, distance_km, time_min, road, type   (roads are two-way)

The map is returned as:
    graph[place][neighbour] = (distance_km, time_min)
    coords[place] = (lat, lon)
Road names and types are kept separately, so the search code only sees costs:
    road_info[frozenset({a, b})] = {"road": name, "type": highway | main | busy}

Traffic scenarios (traffic.csv: scenario, from, to, time_factor) slow down
some roads. apply_traffic() returns a new graph; distances never change.
"""

import csv
from collections import deque
from pathlib import Path

from support.geo import haversine_km

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ROAD_TYPES = ("highway", "main", "busy")


def load_places(path=DATA_DIR / "places.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        return {row["name"].strip(): (float(row["lat"]), float(row["lon"])) for row in csv.DictReader(f)}


def load_roads(places, path=DATA_DIR / "roads.csv"):
    graph = {name: {} for name in places}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            a, b = row["from"].strip(), row["to"].strip()
            costs = (float(row["distance_km"]), float(row["time_min"]))
            for x, y in ((a, b), (b, a)):
                if x not in graph:
                    raise ValueError(f"Unknown place in roads.csv: {x!r}")
                graph[x][y] = costs
    return graph


def load_road_info(path=DATA_DIR / "roads.csv"):
    """Return {frozenset({a, b}): {"road": name, "type": type}} for every road."""
    info = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            kind = row.get("type", "main").strip()
            if kind not in ROAD_TYPES:
                raise ValueError(f"Unknown road type {kind!r} for {row['from']} - {row['to']}")
            info[frozenset((row["from"].strip(), row["to"].strip()))] = {"road": row.get("road", "").strip(), "type": kind}
    return info


def load_traffic(path=DATA_DIR / "traffic.csv"):
    """Return {scenario: {frozenset({a, b}): time_factor}}."""
    scenarios = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            factor = float(row["time_factor"])
            if factor < 1:
                raise ValueError(f"Traffic can only slow a road down (factor {factor} < 1)")
            road = frozenset((row["from"].strip(), row["to"].strip()))
            scenarios.setdefault(row["scenario"].strip(), {})[road] = factor
    return scenarios


def apply_traffic(graph, factors):
    """Return a copy of graph with each listed road's time multiplied by its factor."""
    jammed = {a: dict(nbrs) for a, nbrs in graph.items()}
    for road, factor in factors.items():
        a, b = tuple(road)
        if b not in graph.get(a, {}):
            raise ValueError(f"Traffic on a road that does not exist: {a} - {b}")
        km, mins = graph[a][b]
        jammed[a][b] = jammed[b][a] = (km, round(mins * factor))
    return jammed


def avoid_places(graph, places):
    """Return a copy of graph without the given places and their roads.

    Used for "avoid this area" requests, e.g. a road closure or a protest.
    """
    places = set(places)
    unknown = places - set(graph)
    if unknown:
        raise ValueError(f"Unknown place(s) to avoid: {', '.join(sorted(unknown))}")
    return {a: {b: c for b, c in nbrs.items() if b not in places}
            for a, nbrs in graph.items() if a not in places}


def load_map(data_dir=DATA_DIR):
    """Return (graph, coords) for the whole map."""
    coords = load_places(Path(data_dir) / "places.csv")
    graph = load_roads(coords, Path(data_dir) / "roads.csv")
    return graph, coords


def validate(graph, coords):
    """Return a list of problems found in the map (empty if the map is fine)."""
    problems = []
    for a, nbrs in graph.items():
        for b, (km, mins) in nbrs.items():
            if a >= b:
                continue  # check each two-way road once
            if km <= 0 or mins <= 0:
                problems.append(f"{a} - {b}: costs must be positive")
            straight = haversine_km(coords[a], coords[b])
            if km < straight:
                problems.append(f"{a} - {b}: {km} km is shorter than the straight line ({straight:.2f} km)")

    isolated = [p for p, nbrs in graph.items() if not nbrs]
    problems += [f"{p}: no roads" for p in isolated]

    start = next(iter(graph))
    seen = {start}
    queue = deque([start])
    while queue:
        for nbr in graph[queue.popleft()]:
            if nbr not in seen:
                seen.add(nbr)
                queue.append(nbr)
    problems += [f"{p}: cannot be reached from {start}" for p in graph if p not in seen and p not in isolated]
    return problems


if __name__ == "__main__":
    g, c = load_map()
    roads = sum(len(n) for n in g.values()) // 2
    print(f"{len(g)} places, {roads} roads")
    types = [r["type"] for r in load_road_info().values()]
    print(", ".join(f"{types.count(t)} {t}" for t in ROAD_TYPES))
    for name, factors in load_traffic().items():
        print(f"traffic scenario {name}: {len(factors)} slow roads")
    issues = validate(g, c)
    print("\n".join(issues) if issues else "Map OK: no problems found")
