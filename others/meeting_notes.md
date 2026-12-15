# Meeting notes

Kept by Nawrose Naomi. Three lines per meeting: what was done, what is next, who owns it.

## Week 1 (Nov 1 – Nov 7)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Decided**
- Project: Dhaka Route Finder (BFS, UCS, A* on a map of Dhaka; shortest vs fastest route).
- Roles: Abdullah map data; Pakeezah problem formulation, BFS and UCS; Fatin GitHub, A* and heuristics; Nawrose visualisation, experiments and documents.
- Shared graph format: `graph[place][neighbour] = (km, min)`. Every search returns `(path, cost, stats)`.
- Each member commits their own work, at least twice a week.

**Next (Week 2)**
| Who | Task |
|---|---|
| Abdullah | `data/roads.csv`, `support/graph.py` loader with checks, tests |
| Pakeezah | `support/search.py` (BFS, UCS), tests matching the hand trace |
| Fatin | `support/astar.py` (A*, heuristics), admissibility check, tests |
| Nawrose | `support/visualize.py` (map drawing), tests, example figures |

## Week 2 (Nov 8 – Nov 14)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- Map data: 18 places and 30 roads with km and minutes; loader checks pass.
- BFS and UCS match the Week 1 hand trace; A* gives the same costs as UCS with fewer expansions.
- Map drawing with the route highlighted; first two figures (shortest vs fastest).

**Next (Week 3)**
| Who | Task |
|---|---|
| Abdullah | Road names and types (highway, main, busy) in the data |
| Pakeezah | Step-by-step directions for a route |
| Fatin | `main.py` text menu and command-line options |
| Nawrose | Side-by-side BFS / UCS / A* figure |

## Week 3 (Nov 15 – Nov 21)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- Road names and types added; directions merge steps on the same road.
- `main.py` runs all three algorithms and prints a comparison table.
- Comparison figure: BFS uses fewer roads but a longer route than UCS and A*.

**Next (Week 4: project update in class 12)**
| Who | Task |
|---|---|
| Everyone | Own 2-page update report; own part of the 5-minute talk |
| Nawrose | Update slides |
| Fatin | README refresh, final repo check before the deadline |

## Week 4 (Nov 22 – Nov 28)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- Project update in class 12: slides, code and each member's 2-page update report on GitHub before the deadline.
- Each member presented their own part of the 5-minute talk.

**Next (Week 5, midterm week: light tasks)**
| Who | Task |
|---|---|
| Abdullah | Traffic scenarios in `data/traffic.csv` |
| Pakeezah | Re-planning when traffic changes the costs |
| Fatin | Cross-check UCS and A* against networkx |
| Nawrose | Experiment runner that saves results to CSV |

## Week 5 (Nov 29 – Dec 5)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- Three traffic scenarios; re-planning shows when to switch routes.
- UCS and A* match networkx on every pair, both objectives, all scenarios.
- `python -m support.experiments` runs every algorithm on all 306 pairs.

**Next (Week 6)**
| Who | Task |
|---|---|
| Abdullah | "Avoid this area" option |
| Pakeezah | Run the experiments and write up the results |
| Fatin | Heuristic study: weighted A* |
| Nawrose | Charts and showcase figures |

## Week 6 (Dec 6 – Dec 12)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- "Avoid this area" option; the map stays connected whichever single place is removed.
- All-pairs experiments (4,590 runs): A* expands 53% fewer places than UCS for distance, 36% for time; BFS is not optimal in about 37% of pairs.
- Heuristic study: weights up to 1 stay optimal; w = 3 loses optimality in about 1 route in 5.
- Charts and showcase figures in `others/figures/`.

**Next (Week 7: final report draft)**
| Who | Task |
|---|---|
| Abdullah | Report sections: data and map model, traffic |
| Pakeezah | Report sections: problem formulation, BFS and UCS, results |
| Fatin | Report sections: A* and heuristics; traffic and avoid options in `main.py`; final README |
| Nawrose | Report sections: visualisation and experiment setup; demo video script |

## Week 7 (Dec 13 – Dec 19)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- Every member wrote their report sections in `others/report_sections/`.
- `main.py` handles traffic and places to avoid; final README written.
- Demo video script ready.

**Next (Week 8)**
| Who | Task |
|---|---|
| Abdullah | Final slides; expand map and traffic sections |
| Pakeezah | References and proofreading; expand algorithm and results sections |
| Fatin | Expand A* sections; tidy READMEs and folders |
| Nawrose | Map overview figure; assemble and print the final report; record the demo video |

## Week 8 (Dec 20 – Dec 26)

Present: Abdullah, Pakeezah, Fatin, Nawrose

**Done**
- Final report (7 pages), final slides (12 slides, 3 per member), references checked.

**Next (Week 9)**
- Everyone: rehearse own 3 slides with the speaker notes in `others/presentation/`; Nawrose keeps time.
- Submit everything on GitHub before class 23; bring the printed report (both-sided) to class 23; present in class 24.
