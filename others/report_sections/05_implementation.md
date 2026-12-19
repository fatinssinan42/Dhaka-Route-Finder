<!-- Owner: Nawrose Naomi -->

# V. Implementation

The project is written in Python 3 using only the standard library for the search itself (heapq for priority queues, collections.deque for BFS); networkx [7] and matplotlib [8] are used only for drawing and for an independent correctness check. The repository follows the structure required by the course [2]: main.py runs the program, data/ holds the map, support/ holds the modules (Table VII) and others/ holds the reports, slides, notes and figures.

Table: Modules and Owners
| Module | Purpose | Owner |
|---|---|---|
| graph.py | Load and validate the map; traffic; avoid places | Abdullah |
| search.py, directions.py, replan.py | BFS, UCS; directions; re-planning | Pakeezah |
| geo.py, astar.py, main.py | Haversine; A*, heuristics; program | Fatin |
| visualize.py, experiments.py, charts.py, webmap.py | Maps; experiments; charts; web map | Nawrose |

**Program.** main.py offers a numbered menu or command-line options for the start, the destination, the objective, an optional traffic scenario and places to avoid. It runs BFS, UCS and A*, prints a comparison table (cost, roads, nodes expanded, largest frontier, run time) and step-by-step directions in which consecutive steps on the same road are merged. With traffic it also explains whether the usual route should be kept or changed, and by how much time. A --plot option saves a map of the routes, and a --web option opens the route in the interactive browser map. A shortened example of the output:

```
$ python main.py --start "Gulshan 1" --goal "Dhanmondi 27"
         --objective time --traffic hatirjheel_jam
Algorithm       Cost  Roads  Expanded  Frontier
BFS          53.0 min     2         5         6
UCS          36.0 min     3        11         7
A*           36.0 min     3         7         8
Best route (A*):
 1. Gulshan 1 -> Mohakhali via Gulshan-Mohakhali Road
 2. Mohakhali -> Farmgate via Tejgaon Link Road
 3. Farmgate -> Dhanmondi 27 via Manik Mia Avenue
 Total: 7.7 km, about 36 min
Compared with normal traffic: the usual route now takes
53 min instead of 25 min. Switch: 36 min, saving 17 min.
```

**Visualisation.** Each place is drawn at its real longitude and latitude so the map keeps the shape of the city. Roads are grey, the route is red, the start is a green square, the goal a blue triangle, and places expanded by the search are shaded (Fig. 2).

![Fig. 2. Uttara to Motijheel (shortest). BFS and UCS expand 16-17 places; A* expands 14 and finds the same 24.4 km route as UCS, while BFS returns a 26.5 km route with fewer roads.](../figures/showcase_explored.png)

**Interactive Offline Web Map.** To let users explore routes interactively without running a web server, `support/webmap.py` precomputes every ordered start-goal pair (306 pairs) across both objectives (distance and time), all four traffic states (normal plus the three traffic scenarios), and all three Python search implementations (BFS, UCS and A*). Each precomputed result stores the chosen path, total cost, expanded count, maximum frontier size and exact `expanded_order`, embedded directly as compact JSON inside a single self-contained HTML/SVG file (`others/web_map.html`). Because all routes and coordinates are embedded in the file, the page works completely offline while optionally overlaying OpenStreetMap street tiles when an internet connection is available. Users can select any two places, switch objectives or traffic scenarios, compare all three algorithms side by side, inspect turn-by-turn directions and traffic re-planning advice, and animate the search expansion order step by step (Fig. 3). Passing `--web` to `main.py` generates the file and opens it directly to the requested route via URL hash parameters.

![Fig. 3. Interactive offline web map (`others/web_map.html`) showing Uttara to Motijheel (shortest route) with A* selected, numbered expansion order on explored places, and side-by-side BFS, UCS and A* comparison cards.](../figures/web_map.png)

**Testing.** The project has 76 unit tests (Table VIII). Beyond tests of each function on small hand-checked maps, a cross-check compares the costs from our UCS and A* with networkx's implementation of Dijkstra's algorithm [5], [7] for all 324 ordered pairs, both objectives and all four maps (normal and three traffic scenarios): 2,592 comparisons, all equal.

Table: Unit Tests
| Test file | What it checks | Tests |
|---|---|---|
| test_graph | Data checks, road types, traffic, avoid | 17 |
| test_search, test_directions, test_replan, test_webmap | Hand trace, edge cases, directions, re-planning, web map data | 23 |
| test_astar, test_heuristic_study, test_crosscheck, test_main | Heuristics, admissibility, networkx, program | 26 |
| test_visualize, test_experiments, test_charts | Figures, experiment runner, charts | 10 |
