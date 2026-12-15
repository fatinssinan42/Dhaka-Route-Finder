"""Charts for the reports and slides, made from the experiment results.

Run from the repository root (after the experiments and heuristic study):
    python -m support.charts      # writes PNG files to others/figures/

Each algorithm keeps the same colour in every chart. Bars carry their
values as labels, and line charts use markers, so the charts still read
when printed in black and white.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "others" / "results"
FIGURES = ROOT / "others" / "figures"

COLOURS = {"ucs": "#2a78d6", "bfs": "#eb6834", "astar": "#1baf7a"}
LABELS = {"bfs": "BFS", "ucs": "UCS", "astar": "A*"}
ORDER = ("bfs", "ucs", "astar")
INK = "#333333"
GRID = "#e6e6e6"


def _style(ax, title, ylabel):
    ax.set_title(title, fontsize=12, loc="left", color=INK)
    ax.set_ylabel(ylabel, color=INK)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#999999")
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors=INK)


def _save(fig, name):
    FIGURES.mkdir(parents=True, exist_ok=True)
    path = FIGURES / name
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return path


def _load(name):
    with open(RESULTS / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def grouped_bars(summary, measure, ylabel, title, name, traffic="none", fmt="{:.2f}"):
    """One group per objective, one bar per algorithm."""
    rows = [r for r in summary if r["traffic"] == traffic]
    objectives = ["distance", "time"]
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    width = 0.26
    for i, alg in enumerate(ORDER):
        values = [float(next(r[measure] for r in rows if r["objective"] == o and r["algorithm"] == alg))
                  for o in objectives]
        xs = [j + (i - 1) * (width + 0.02) for j in range(len(objectives))]
        bars = ax.bar(xs, values, width, color=COLOURS[alg], label=LABELS[alg])
        ax.bar_label(bars, labels=[fmt.format(v) for v in values], padding=2, fontsize=9, color=INK)
    ax.set_xticks(range(len(objectives)), ["Shortest (distance)", "Fastest (time)"])
    _style(ax, title, ylabel)
    ax.legend(frameon=False, ncol=3, loc="upper left", bbox_to_anchor=(0, -0.12))
    return _save(fig, name)


def bfs_extra_cost(rows, name="bfs_extra_cost.png"):
    """Histogram: how much longer the BFS route is than the optimal route."""
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    data, labels = [], []
    for objective in ("distance", "time"):
        opt = {(r["start"], r["goal"]): float(r["cost"]) for r in rows
               if r["traffic"] == "none" and r["algorithm"] == "ucs" and r["objective"] == objective}
        extra = [(float(r["cost"]) - opt[(r["start"], r["goal"])]) / opt[(r["start"], r["goal"])] * 100
                 for r in rows if r["traffic"] == "none" and r["algorithm"] == "bfs" and r["objective"] == objective]
        worse = [e for e in extra if e > 1e-9]
        data.append(worse)
        labels.append(f"{objective}: {len(worse)} of {len(extra)} BFS routes are not optimal")
    _, _, groups = ax.hist(data, bins=range(0, 170, 10), color=[COLOURS["bfs"], "#f5b08f"], edgecolor="white",
                           label=labels)
    for patch in groups[1]:
        patch.set_hatch("///")  # second series also differs by texture, for print
    _style(ax, "BFS routes that are not optimal: how much worse", "Number of start-goal pairs")
    ax.set_xlabel("Extra cost compared with the optimal route (%)", color=INK)
    ax.legend(frameon=False, fontsize=9)
    return _save(fig, name)


def traffic_impact(summary, name="traffic_impact.png"):
    """Average fastest time on the normal map and in each traffic scenario."""
    scenarios = ["none", "hatirjheel_jam", "old_dhaka_rush", "office_rush"]
    labels = ["Normal", "Hatirjheel jam", "Old Dhaka rush", "Office rush"]
    values = [float(next(r["cost"] for r in summary if r["traffic"] == s and r["objective"] == "time"
                         and r["algorithm"] == "ucs")) for s in scenarios]
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    bars = ax.bar(labels, values, 0.55, color=COLOURS["ucs"])
    ax.bar_label(bars, labels=[f"{v:.1f} min" for v in values], padding=2, fontsize=9, color=INK)
    _style(ax, "Average fastest trip time under traffic (306 pairs)", "Minutes")
    return _save(fig, name)


def heuristic_weights(study, name="heuristic_weights.png"):
    """Weighted A*: expansions fall as w grows, but optimality is lost."""
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
    for objective, marker, style in (("distance", "o", "-"), ("time", "s", "--")):
        rs = [r for r in study if r["objective"] == objective]
        ws = [float(r["weight"]) for r in rs]
        axes[0].plot(ws, [float(r["avg_expanded"]) for r in rs], style, marker=marker, color=COLOURS["astar"],
                     linewidth=2, markersize=7, label=objective)
        axes[1].plot(ws, [float(r["optimal_pct"]) for r in rs], style, marker=marker, color=COLOURS["astar"],
                     linewidth=2, markersize=7, label=objective)
    _style(axes[0], "Nodes expanded per search", "Average nodes expanded")
    _style(axes[1], "Routes that are still optimal", "Optimal routes (%)")
    for ax in axes:
        ax.set_xlabel("Heuristic weight w  (0 = UCS, 1 = A*)", color=INK)
        ax.axvline(1, color="#999999", linewidth=1, linestyle=":")
        ax.legend(frameon=False)
    return _save(fig, name)


def map_overview(name="map_overview.png"):
    """The whole map, with the road type shown by line style and width."""
    import networkx as nx

    from support.graph import load_map, load_road_info
    from support.visualize import draw_map

    graph, coords = load_map()
    info = load_road_info()
    fig, ax = plt.subplots(figsize=(6.4, 7))
    draw_map(graph, coords, title="The map: 18 places and 30 roads", ax=ax)
    g = nx.Graph([(a, b) for a in graph for b in graph[a]])
    pos = {p: (lon, lat) for p, (lat, lon) in coords.items()}
    styles = {"highway": ("#1c5cab", 3.2, "solid"), "main": ("#555555", 1.8, "solid"), "busy": ("#888888", 1.6, "dashed")}
    for kind, (colour, width, style) in styles.items():
        edges = [tuple(r) for r, v in info.items() if v["type"] == kind]
        nx.draw_networkx_edges(g, pos, edgelist=edges, ax=ax, edge_color=colour, width=width, style=style,
                               label=f"{kind} road")
    ax.legend(frameon=False, loc="upper right", fontsize=8)
    return _save(fig, name)


def showcase_figures():
    """Map figures: explored places for each algorithm, and a re-plan under traffic."""
    from support.astar import astar
    from support.graph import apply_traffic, load_map, load_traffic
    from support.search import bfs, ucs
    from support.visualize import compare_figure

    graph, coords = load_map()
    start, goal = "Uttara", "Motijheel"
    runs = [("BFS", bfs(graph, start, goal)), ("UCS", ucs(graph, start, goal)),
            ("A*", astar(graph, coords, start, goal))]
    results = [{"label": n, "path": p, "cost": c, "unit": "km", "stats": s} for n, (p, c, s) in runs]
    compare_figure(graph, coords, results, f"{start} to {goal}: shortest route (orange = places expanded)",
                   FIGURES / "showcase_explored.png")

    start, goal = "Gulshan 1", "Dhanmondi 27"
    jammed = apply_traffic(graph, load_traffic()["hatirjheel_jam"])
    runs = [("Normal traffic", graph), ("Hatirjheel jam", jammed)]
    results = []
    for label, g in runs:
        p, c, s = ucs(g, start, goal, "time")
        results.append({"label": label, "path": p, "cost": c, "unit": "min", "stats": s})
    compare_figure(graph, coords, results, f"{start} to {goal}: fastest route re-planned under traffic",
                   FIGURES / "showcase_replan.png")


def main():
    summary = _load("summary.csv")
    rows = _load("all_pairs.csv")
    made = [
        grouped_bars(summary, "expanded", "Average nodes expanded", "Search effort (306 pairs)",
                     "nodes_expanded.png"),
        grouped_bars(summary, "time_ms", "Median run time (ms)", "Run time per search (306 pairs)",
                     "run_time.png", fmt="{:.3f}"),
        bfs_extra_cost(rows),
        traffic_impact(summary),
    ]
    if (RESULTS / "heuristic_study.csv").exists():
        made.append(heuristic_weights(_load("heuristic_study.csv")))
    made.append(map_overview())
    showcase_figures()
    for path in made:
        print(f"saved {path.name}")
    print("saved showcase_explored.png, showcase_replan.png")


if __name__ == "__main__":
    main()
