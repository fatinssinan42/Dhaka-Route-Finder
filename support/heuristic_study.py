"""Heuristic study: how the A* heuristic changes speed and optimality.

Runs A* on all 306 pairs with the heuristic scaled by a weight w:
    w = 0    -> plain UCS (no heuristic)
    w = 1    -> A* with the admissible straight-line heuristic
    w > 1    -> weighted A*: greedier, may return a longer route

Run from the repository root:
    python -m support.heuristic_study   # writes others/results/heuristic_study.csv
"""

import statistics
from pathlib import Path

from support.astar import astar
from support.graph import load_map

WEIGHTS = (0, 0.5, 1, 1.5, 2, 3)
OUT = Path(__file__).resolve().parent.parent / "others" / "results" / "heuristic_study.csv"


def study(graph, coords, weights=WEIGHTS, objectives=("distance", "time")):
    """Return one summary row per (objective, weight)."""
    rows = []
    for objective in objectives:
        optimal = {}
        for start in graph:
            for goal in graph:
                if start != goal:
                    optimal[(start, goal)] = astar(graph, coords, start, goal, objective, heuristic=lambda p: 0)[1]
        for w in weights:
            expanded, excess, n_optimal = [], [], 0
            for (start, goal), best in optimal.items():
                if w == 0:
                    _, cost, stats = astar(graph, coords, start, goal, objective, heuristic=lambda p: 0)
                else:
                    _, cost, stats = astar(graph, coords, start, goal, objective, weight=w)
                expanded.append(stats["expanded"])
                excess.append((cost - best) / best * 100)
                n_optimal += cost <= best + 1e-9
            rows.append({
                "objective": objective, "weight": w,
                "avg_expanded": round(statistics.mean(expanded), 2),
                "optimal_pct": round(100 * n_optimal / len(optimal), 1),
                "avg_extra_cost_pct": round(statistics.mean(excess), 2),
                "max_extra_cost_pct": round(max(excess), 2),
            })
    return rows


def main():
    import csv

    graph, coords = load_map()
    rows = study(graph, coords)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{'objective':<10}{'w':>5}{'expanded':>10}{'optimal %':>11}{'avg extra %':>13}{'max extra %':>13}")
    for r in rows:
        print(f"{r['objective']:<10}{r['weight']:>5g}{r['avg_expanded']:>10.2f}{r['optimal_pct']:>11.1f}"
              f"{r['avg_extra_cost_pct']:>13.2f}{r['max_extra_cost_pct']:>13.2f}")
    print(f"saved {OUT}")


if __name__ == "__main__":
    main()
