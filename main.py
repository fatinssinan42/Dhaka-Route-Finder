"""Dhaka Route Finder - CSE 440 Artificial Intelligence, Group 9.

Finds the shortest or fastest route between two places in Dhaka with
BFS, UCS and A* search, and compares the algorithms.

Run without arguments for an interactive menu, or give options, e.g.
    python main.py --start "Gulshan 1" --goal "Dhanmondi 27" --objective time --plot
"""

import argparse
import sys
from pathlib import Path

from support.astar import astar
from support.directions import format_directions, route_steps
from support.graph import load_map, load_road_info
from support.search import bfs, ucs

ALGORITHMS = ("bfs", "ucs", "astar")
LABELS = {"bfs": "BFS", "ucs": "UCS", "astar": "A*"}
UNITS = {"distance": "km", "time": "min"}
FIGURES = Path(__file__).resolve().parent / "others" / "figures"


def run(name, graph, coords, start, goal, objective):
    if name == "bfs":
        return bfs(graph, start, goal, objective)
    if name == "ucs":
        return ucs(graph, start, goal, objective)
    return astar(graph, coords, start, goal, objective)


def solve(graph, coords, start, goal, objective="distance", algorithms=ALGORITHMS):
    """Run each algorithm and return a list of result dicts."""
    results = []
    for name in algorithms:
        path, cost, stats = run(name, graph, coords, start, goal, objective)
        results.append({"name": name, "label": LABELS[name], "path": path, "cost": cost,
                        "unit": UNITS[objective], "stats": stats})
    return results


def print_report(graph, road_info, start, goal, objective, results):
    unit = UNITS[objective]
    goal_word = "shortest" if objective == "distance" else "fastest"
    print(f"\n{start} -> {goal} ({goal_word} route)\n")
    print(f"{'Algorithm':<10}{'Cost':>10}{'Roads':>7}{'Expanded':>10}{'Frontier':>10}{'Time (ms)':>11}")
    for r in results:
        s = r["stats"]
        if r["path"] is None:
            print(f"{r['label']:<10}{'no route':>10}")
            continue
        print(f"{r['label']:<10}{r['cost']:>7.1f} {unit:<3}{len(r['path']) - 1:>6}{s['expanded']:>10}"
              f"{s['max_frontier']:>10}{s['time_ms']:>11.3f}")

    # cheapest route; on a tie prefer the optimal algorithms (A*, then UCS)
    preference = {"astar": 0, "ucs": 1, "bfs": 2}
    best = min((r for r in results if r["path"]), key=lambda r: (round(r["cost"], 6), preference[r["name"]]),
               default=None)
    if best is None:
        print("\nNo route exists between these places.")
        return
    print(f"\nBest route ({best['label']}):")
    for line in format_directions(route_steps(graph, best["path"], road_info)):
        print("  " + line)


def save_plot(graph, coords, start, goal, objective, results):
    from support.visualize import draw_map  # matplotlib is only needed for plots

    safe = lambda s: s.replace(" ", "_").replace("/", "")  # noqa: E731
    file = FIGURES / f"route_{safe(start)}_to_{safe(goal)}_{objective}.png"
    goal_word = "shortest" if objective == "distance" else "fastest"
    available = [r for r in results if r["path"]]
    if not available:
        print("No route to plot.")
        return
    best = min(available, key=lambda r: r["cost"])
    draw_map(graph, coords, best["path"], f"{start} to {goal} ({goal_word})",
             f"{best["label"]}: {best["cost"]:g} {best["unit"]}", save_path=file)
    print(f"\nFigure saved to {file}")


def choose(prompt, options):
    """Ask the user to pick one option by number."""
    for i, opt in enumerate(options, 1):
        print(f"  {i:>2}. {opt}")
    while True:
        answer = input(f"{prompt} [1-{len(options)}]: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]
        print("  Please type one of the numbers above.")


def interactive(places):
    print("Dhaka Route Finder (CSE 440, Group 9)\n")
    print("Where are you starting?")
    start = choose("Start", places)
    print("\nWhere do you want to go?")
    goal = choose("Destination", places)
    print("\nWhat matters most?")
    objective = choose("Objective", ["distance", "time"])
    plot = input("\nSave a map of the routes? [y/N]: ").strip().lower() == "y"
    return argparse.Namespace(start=start, goal=goal, objective=objective, algorithm="all", plot=plot)


def parse_args(argv, places):
    p = argparse.ArgumentParser(description="Find the shortest or fastest route between places in Dhaka.")
    p.add_argument("--start", help="start place, e.g. \"Gulshan 1\"")
    p.add_argument("--goal", help="destination, e.g. \"Dhanmondi 27\"")
    p.add_argument("--objective", choices=["distance", "time"], default="distance")
    p.add_argument("--algorithm", choices=["all", *ALGORITHMS], default="all")
    p.add_argument("--plot", action="store_true", help="save a comparison map to others/figures/")
    p.add_argument("--list", action="store_true", help="list the places and exit")
    args = p.parse_args(argv)
    for name in (args.start, args.goal):
        if name is not None and name not in places:
            p.error(f"unknown place {name!r}; use --list to see the places")
    return args


def main(argv=None):
    graph, coords = load_map()
    road_info = load_road_info()
    places = sorted(graph)
    argv = sys.argv[1:] if argv is None else argv

    if not argv:
        args = interactive(places)
    else:
        args = parse_args(argv, places)
        if args.list:
            print("\n".join(places))
            return
        if not (args.start and args.goal):
            print("Please give both --start and --goal (or run without options for the menu).")
            return

    algorithms = ALGORITHMS if args.algorithm == "all" else (args.algorithm,)
    results = solve(graph, coords, args.start, args.goal, args.objective, algorithms)
    print_report(graph, road_info, args.start, args.goal, args.objective, results)
    if args.plot:
        save_plot(graph, coords, args.start, args.goal, args.objective, results)


if __name__ == "__main__":
    main()
