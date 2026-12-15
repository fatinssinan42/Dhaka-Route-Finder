"""Experiments: run every algorithm on every pair of places and record the results.

Each row of the results has the columns agreed in Week 1:
    algorithm, objective, start, goal, cost, roads, expanded, max_frontier, time_ms, traffic

Run from the repository root:
    python -m support.experiments            # writes others/results/all_pairs.csv
"""

import argparse
import csv
import statistics
from pathlib import Path

from support.astar import astar
from support.graph import apply_traffic, load_map, load_traffic
from support.search import bfs, ucs

COLUMNS = ["algorithm", "objective", "start", "goal", "cost", "roads", "expanded", "max_frontier", "time_ms", "traffic"]
RESULTS = Path(__file__).resolve().parent.parent / "others" / "results"


def algorithms(coords):
    """The three algorithms, all called as f(graph, start, goal, objective)."""
    return {
        "bfs": bfs,
        "ucs": ucs,
        "astar": lambda g, s, t, o: astar(g, coords, s, t, o),
    }


def run_all_pairs(graph, coords, objectives=("distance", "time"), repeats=5, traffic="none"):
    """Run every algorithm on every ordered pair of different places.

    Each search is repeated `repeats` times and the median run time is kept,
    because a single search on a small map takes only microseconds.
    """
    rows = []
    for name, search in algorithms(coords).items():
        for objective in objectives:
            for start in graph:
                for goal in graph:
                    if start == goal:
                        continue
                    times = []
                    for _ in range(repeats):
                        path, cost, stats = search(graph, start, goal, objective)
                        times.append(stats["time_ms"])
                    rows.append({
                        "algorithm": name, "objective": objective, "start": start, "goal": goal,
                        "cost": round(cost, 3), "roads": len(path) - 1, "expanded": stats["expanded"],
                        "max_frontier": stats["max_frontier"], "time_ms": round(statistics.median(times), 4),
                        "traffic": traffic,
                    })
    return rows


def summarize(rows):
    """Average each measure per (traffic, objective, algorithm)."""
    groups = {}
    for r in rows:
        groups.setdefault((r["traffic"], r["objective"], r["algorithm"]), []).append(r)
    summary = []
    for (traffic, objective, algorithm), rs in groups.items():
        summary.append({
            "traffic": traffic, "objective": objective, "algorithm": algorithm, "pairs": len(rs),
            **{k: round(statistics.mean(float(r[k]) for r in rs), 3)
               for k in ("cost", "roads", "expanded", "max_frontier", "time_ms")},
        })
    return summary


def save_csv(rows, path, columns=None):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columns or list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main(argv=None):
    p = argparse.ArgumentParser(description="Run all-pairs experiments for BFS, UCS and A*.")
    p.add_argument("--repeats", type=int, default=5, help="runs per search for timing (median is kept)")
    p.add_argument("--out", default=str(RESULTS / "all_pairs.csv"))
    p.add_argument("--no-traffic", action="store_true", help="skip the traffic scenarios")
    args = p.parse_args(argv)

    graph, coords = load_map()
    rows = run_all_pairs(graph, coords, repeats=args.repeats)
    if not args.no_traffic:
        for name, factors in load_traffic().items():
            rows += run_all_pairs(apply_traffic(graph, factors), coords, objectives=("time",),
                                  repeats=args.repeats, traffic=name)
    save_csv(rows, args.out, COLUMNS)
    summary = summarize(rows)
    save_csv(summary, Path(args.out).with_name("summary.csv"))

    print(f"{len(rows)} runs saved to {args.out}")
    print(f"{'traffic':<16}{'objective':<10}{'alg':<7}{'cost':>8}{'roads':>7}{'expanded':>10}{'time ms':>9}")
    for s in summary:
        print(f"{s['traffic']:<16}{s['objective']:<10}{s['algorithm']:<7}{s['cost']:>8.2f}{s['roads']:>7.2f}"
              f"{s['expanded']:>10.2f}{s['time_ms']:>9.4f}")


if __name__ == "__main__":
    main()
