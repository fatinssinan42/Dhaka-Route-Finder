"""Re-plan a route when road costs change (for example, a traffic jam).

The old route was the best one before the change. After the change it may
cost more, and a different route may now be better. replan() answers:
how much worse did the old route get, and what should the traveller do now?
"""

from support.search import path_cost, ucs


def replan(before, after, start, goal, objective="time", search=ucs):
    """Compare the best route before and after a change in road costs.

    before, after: graphs with the same places and roads but different costs.
    search: any function search(graph, start, goal, objective) -> (path, cost, stats).
    """
    old_path, old_cost, _ = search(before, start, goal, objective)
    if old_path is None:
        return {"old_path": None, "new_path": None, "changed": False}
    old_cost_now = path_cost(after, old_path, objective)
    new_path, new_cost, stats = search(after, start, goal, objective)
    return {
        "old_path": old_path,
        "old_cost": old_cost,            # what the old route cost before the change
        "old_cost_now": old_cost_now,    # what the old route costs after the change
        "new_path": new_path,
        "new_cost": new_cost,
        "changed": new_path != old_path,
        "saving": old_cost_now - new_cost,  # gained by switching to the new route
        "stats": stats,
    }


def describe(result, unit="min"):
    """Return a short human-readable summary of a replan() result."""
    if result["old_path"] is None:
        return "No route exists."
    old = " -> ".join(result["old_path"])
    if not result["changed"]:
        return (f"Keep the usual route ({old}). It now takes {result['old_cost_now']:g} {unit} "
                f"instead of {result['old_cost']:g} {unit}.")
    new = " -> ".join(result["new_path"])
    return (f"The usual route ({old}) now takes {result['old_cost_now']:g} {unit} instead of "
            f"{result['old_cost']:g} {unit}. Switch to {new}: {result['new_cost']:g} {unit}, "
            f"saving {result['saving']:g} {unit}.")
