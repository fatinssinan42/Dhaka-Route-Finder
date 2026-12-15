<!-- Owner: Nawrose Naomi -->

# V. Implementation

The project is written in Python 3 using only the standard library for the search itself (heapq for priority queues, collections.deque for BFS); networkx [7] and matplotlib [8] are used only for drawing and for an independent correctness check. The repository follows the structure required by the course [2]: main.py runs the program, data/ holds the map, support/ holds the modules (Table IV) and others/ holds the reports, slides, notes and figures.

Table: Modules and Owners
| Module | Purpose | Owner |
|---|---|---|
| graph.py | Load and validate the map; traffic; avoid places | Abdullah |
| search.py, directions.py, replan.py | BFS, UCS; directions; re-planning | Pakeezah |
| geo.py, astar.py, main.py | Haversine; A*, heuristics; program | Fatin |
| visualize.py, experiments.py, charts.py | Maps; experiments; charts | Nawrose |

**Program.** main.py offers a numbered menu or command-line options for the start, the destination, the objective, an optional traffic scenario and places to avoid. It runs BFS, UCS and A*, prints a comparison table (cost, roads, nodes expanded, largest frontier, run time) and step-by-step directions in which consecutive steps on the same road are merged. With traffic it also explains whether the usual route should be kept or changed, and by how much time. A --plot option saves a map of the routes.

**Visualisation.** Each place is drawn at its real longitude and latitude so the map keeps the shape of the city. Roads are grey, the route is red, the start is a green square, the goal a blue triangle, and places expanded by the search are shaded (Fig. 1).

![Fig. 1. Uttara to Motijheel (shortest). BFS and UCS expand 16-17 places; A* expands 14 and finds the same 24.4 km route as UCS, while BFS returns a 26.5 km route with fewer roads.](others/figures/showcase_explored.png)

**Testing.** The project has 67 unit tests. Beyond tests of each function on small hand-checked maps, a cross-check compares the costs from our UCS and A* with networkx's implementation of Dijkstra's algorithm [5], [7] for all 324 ordered pairs, both objectives and all four maps (normal and three traffic scenarios): 2,592 comparisons, all equal.
