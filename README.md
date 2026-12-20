# Dhaka Route Finder

**CSE 440 Artificial Intelligence, Section 1, Project Group 9, North South University**

Dhaka Route Finder finds the best route between 18 well-known places in Dhaka using three search algorithms from the course: **Breadth-First Search (BFS)**, **Uniform Cost Search (UCS)** and **A\* search**. Every road has two costs, distance (km) and travel time (min), so the user can ask for the **shortest** or the **fastest** route, and the answers are often different. The program also handles **traffic scenarios**, **re-planning** and **places to avoid**, and draws the routes on a map.

## Final project

- [One-minute demo video](others/demo_video.mp4) shows the Python command, the interactive map, a traffic reroute, and the saved route plot. The video is silent and captioned. [Direct MP4](https://raw.githubusercontent.com/fatinssinan42/Dhaka-Route-Finder/main/others/demo_video.mp4)
- [Final presentation](others/final_presentation.pptx) opens with the embedded demo. Download the file to run the slideshow.
- [Final report (PDF)](others/final_report.pdf) covers the design, experiments, and individual contributions.
- [Run the project](#how-to-run) for the setup commands. You can also download [`web_map.html`](others/web_map.html) from GitHub and open the saved file directly in a browser.

The illustration below shows how all three algorithms search the same road network. The program loads road distances and travel times from `data/`, applies the selected traffic or places to avoid, then runs the search and returns the route, directions, and search statistics. In the demo, the normal route takes **25 minutes**. During the simulated Hatirjheel jam that same route takes **53 minutes**, while the fastest alternative takes **36 minutes**.

![Shortest route found by BFS, UCS and A*](others/figures/showcase_explored.png)

## Features

- A map of 18 places and 30 named roads (highway, main and busy roads), validated every time it loads
- BFS, UCS and A* written from scratch, with an admissible straight-line (haversine) heuristic for both distance and time
- Shortest or fastest route, with step-by-step directions
- Three traffic scenarios, with advice on whether to keep or change the usual route
- "Avoid this area": remove places from the map before searching
- Maps of the routes, with the places each algorithm expanded
- Experiments on all 306 start-goal pairs, a weighted-A* heuristic study, and charts
- An interactive web map (`others/web_map.html`): pick any two places, shortest or fastest, any traffic scenario; compare BFS, UCS and A* on a street map and watch each search expand places step by step. It works offline; street tiles appear when online.

![Interactive web map: Uttara to Motijheel, A* route and the places it expanded](others/figures/web_map.png)

## How to run

Requires Python 3.10 or newer.

```bash
pip install -r requirements.txt
python main.py
```

Running `python main.py` with no options opens a menu. Options can also be given directly:

```bash
python main.py --start "Gulshan 1" --goal "Dhanmondi 27"                      # shortest route
python main.py --start "Gulshan 1" --goal "Dhanmondi 27" --objective time     # fastest route
python main.py --start "Gulshan 1" --goal "Dhanmondi 27" --objective time --traffic hatirjheel_jam
python main.py --start "Uttara" --goal "Motijheel" --avoid Banani "Gulshan 1" --plot
python main.py --start "Uttara" --goal "Motijheel" --web                       # open the web map on this route
python main.py --list                                                          # list the places
```

Or open `others/web_map.html` directly in a browser. The web map supports traffic scenarios. Use the CLI when you need to exclude places from a route.

Example output (fastest route under a Hatirjheel jam):

```
Gulshan 1 -> Dhanmondi 27 (fastest route, traffic: hatirjheel_jam)

Algorithm       Cost  Roads  Expanded  Frontier  Time (ms)
BFS          53.0 min     2         5         6      0.016
UCS          36.0 min     3        11         7      0.026
A*           36.0 min     3         7         8      0.085

Best route (A*):
  1. Gulshan 1 -> Mohakhali via Gulshan-Mohakhali Road  (2.4 km, 14 min)
  2. Mohakhali -> Farmgate via Tejgaon Link Road  (3.2 km, 13 min)
  3. Farmgate -> Dhanmondi 27 via Manik Mia Avenue  (2.1 km, 9 min)
  Total: 7.7 km, about 36 min

Compared with normal traffic:
  The usual route (Gulshan 1 -> Kawran Bazar -> Dhanmondi 27) now takes 53 min instead of 25 min.
  Switch to Gulshan 1 -> Mohakhali -> Farmgate -> Dhanmondi 27: 36 min, saving 17 min.
```

Reproduce the experiments and figures:

```bash
python -m support.experiments        # all 306 pairs -> others/results/all_pairs.csv, summary.csv
python -m support.heuristic_study    # weighted A*   -> others/results/heuristic_study.csv
python -m support.charts             # charts        -> others/figures/
python -m support.webmap             # web map       -> others/web_map.html
python -m unittest discover -s support/tests -t .    # 76 tests
```

## Results in brief

| Objective | Algorithm | Avg. cost | Avg. nodes expanded | Optimal routes |
|---|---|---|---|---|
| distance | BFS | 10.38 km | 5.54 | 61.1% |
| distance | UCS | 8.95 km | 9.00 | 100% |
| distance | A\* | 8.95 km | 4.26 | 100% |
| time | BFS | 37.62 min | 5.54 | 64.7% |
| time | UCS | 32.50 min | 9.00 | 100% |
| time | A\* | 32.50 min | 5.74 | 100% |

- UCS and A\* match networkx's Dijkstra on every pair, objective and traffic scenario.
- A\* expands 53% fewer places than UCS for distance and 36% fewer for time.
- For 78 of 306 pairs (25%) the shortest and the fastest route are different.
- Weighted A\* with w = 3 expands fewer places but returns a worse route about 1 time in 5.

Full details: [final report](others/final_report.pdf) and [results analysis](others/notes/results_analysis.md).

## Repository structure

| Path | Contents |
|---|---|
| `main.py` | The program: menu and command-line options |
| `requirements.txt` | Python libraries the project needs |
| `data/` | `places.csv`, `roads.csv`, `traffic.csv` |
| `support/` | Search algorithms, map loader, directions, re-planning, drawing, experiments, charts |
| `support/tests/` | 76 unit tests, including a cross-check against networkx |
| `others/` | Reports, slides, demo video, notes, meeting notes, results and figures |

## Team

| Member | ID | Role |
|---|---|---|
| Abdullah Al Galib | 2232535642 | Map data, road types, traffic scenarios, avoid places |
| Pakeezah Tajwar Wafa | 2222115042 | Problem formulation, BFS and UCS, directions, re-planning, results analysis |
| Fatin Sadab Sinan | 2233176642 | Coordination, GitHub, A* and heuristics, main program, heuristic study |
| Nawrose Naomi | 2231306642 | Visualisation, experiments, charts, documentation, demo video |

## References

1. CSE 440 Artificial Intelligence lecture notes, Volume 2: Search, North South University.
2. S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed., Pearson, 2021.
3. P. E. Hart, N. J. Nilsson and B. Raphael, "A formal basis for the heuristic determination of minimum cost paths," *IEEE Trans. Syst. Sci. Cybern.*, vol. 4, no. 2, pp. 100–107, 1968.
4. I. Pohl, "Heuristic search viewed as path finding in a graph," *Artificial Intelligence*, vol. 1, pp. 193–204, 1970.
