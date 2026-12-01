"""Turn a route (a list of places) into step-by-step directions.

Consecutive steps on the same road are merged, so the traveller reads
"Airport Road: Uttara -> Banani" instead of two separate lines.
"""


def route_steps(graph, path, road_info=None):
    """Return one dict per road segment: from, to, km, min, road."""
    road_info = road_info or {}
    steps = []
    for a, b in zip(path, path[1:]):
        km, mins = graph[a][b]
        road = road_info.get(frozenset((a, b)), {}).get("road", "")
        if steps and road and steps[-1]["road"] == road:
            last = steps[-1]
            last["to"] = b
            last["km"] = round(last["km"] + km, 1)
            last["min"] += mins
        else:
            steps.append({"from": a, "to": b, "km": km, "min": mins, "road": road})
    return steps


def format_directions(steps):
    """Return the directions as printable lines, with a total at the end."""
    if not steps:
        return ["You are already there."]
    lines = []
    for i, s in enumerate(steps, 1):
        via = f" via {s['road']}" if s["road"] else ""
        lines.append(f"{i}. {s['from']} -> {s['to']}{via}  ({s['km']:g} km, {s['min']:g} min)")
    km = round(sum(s["km"] for s in steps), 1)
    mins = sum(s["min"] for s in steps)
    lines.append(f"Total: {km:g} km, about {mins:g} min")
    return lines
