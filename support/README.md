# support

Code used by `main.py`.

| Module | Owner | Purpose |
|---|---|---|
| `graph.py` | Abdullah | Load `data/` into `graph[place][neighbour] = (km, min)`; check the data; traffic; avoid places |
| `search.py` | Pakeezah | BFS and UCS |
| `directions.py` | Pakeezah | Turn a route into step-by-step directions |
| `replan.py` | Pakeezah | Compare the best route before and after a change in costs |
| `geo.py` | Fatin | Straight-line (haversine) distance between two places |
| `astar.py` | Fatin | A* search, distance and time heuristics, weighted A*, admissibility check |
| `heuristic_study.py` | Fatin | Weighted-A* study on all pairs |
| `visualize.py` | Nawrose | Draw the map, a route, explored places, side-by-side comparisons |
| `experiments.py` | Nawrose | Run every algorithm on all 306 pairs and save the results |
| `charts.py` | Nawrose | Charts and figures for the reports and slides |
| `webmap.py` | Nawrose | Interactive web map of every route (`others/web_map.html`) |
| `tests/` | everyone | 76 unit tests, including a cross-check against networkx |

Every search function returns `(path, cost, stats)`, where `stats` holds the
number of nodes expanded, the order of expansion, the largest frontier size
and the run time.
