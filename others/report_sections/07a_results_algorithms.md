<!-- Owner: Pakeezah Tajwar Wafa -->

# VII. Results

## A. Comparing BFS, UCS and A*

Table IX summarises the averages over all 306 pairs on the normal map.

Table: Average Results per Search (306 Pairs, Normal Map)
| Objective | Alg. | Cost | Roads | Expanded | Time (ms) |
|---|---|---|---|---|---|
| distance | BFS | 10.38 km | 2.49 | 5.54 | 0.003 |
| distance | UCS | 8.95 km | 2.73 | 9.00 | 0.008 |
| distance | A* | 8.95 km | 2.73 | 4.26 | 0.014 |
| time | BFS | 37.62 min | 2.49 | 5.54 | 0.003 |
| time | UCS | 32.50 min | 2.68 | 9.00 | 0.008 |
| time | A* | 32.50 min | 2.68 | 5.74 | 0.017 |

**Optimality.** UCS and A* return the same cost for every pair, and both agree with networkx. BFS ignores costs: it returned a worse route in 119 of 306 pairs for distance (38.9%) and 108 for time (35.3%). When BFS is wrong, its route is on average 35% more expensive, and up to 159% longer or 139% slower (Fig. 4). As theory predicts, BFS routes use fewer roads (2.49 vs 2.73 on average).

![Fig. 4. How much worse the BFS route is than the optimal route, for the pairs where BFS is not optimal.](others/figures/bfs_extra_cost.png)

**Effort.** A* expanded fewer places than UCS in 284 of 306 pairs for distance and 279 for time, and never more (Fig. 5). On average it expands 53% fewer places for distance and 36% fewer for time. The time heuristic is weaker because it assumes the fastest highway speed everywhere, which underestimates a lot on busy roads.

![Fig. 5. Average nodes expanded per search.](others/figures/nodes_expanded.png)

**Run time.** On this small map A* is not faster in milliseconds (0.014 ms vs 0.008 ms for distance): each expansion computes a haversine distance, which costs more than the few expansions it saves. On a much larger map the saved expansions would dominate. We report this rather than claim that fewer expansions always mean less time.

**Objectives.** For 78 of the 306 pairs (25%) the shortest and the fastest route are different. Table X shows five example trips. From Gulshan 1 to Dhanmondi 27 the shortest route goes through Mohakhali and Farmgate (7.7 km, 36 min), while the fastest uses Hatirjheel Road and Kawran Bazar (8.6 km, 25 min). From Mohammadpur to Badda, BFS picks a three-road route of 30.0 km, 159% longer than the optimal 11.6 km.

Table: Example Trips (UCS and A* Find the Same Routes)
| Trip | Shortest | Fastest | BFS | Expanded UCS / A* |
|---|---|---|---|---|
| Gulshan 1 → Dhanmondi 27 | 7.7 km via Mohakhali, Farmgate | 25 min via Kawran Bazar | 8.6 km | 9 / 5 |
| Uttara → Motijheel | 24.4 km via Banani, Gulshan 1 | 79 min via Bashundhara | 26.5 km | 17 / 14 |
| Bashundhara → Dhanmondi 27 | 15.5 km via Gulshan 1, Farmgate | 44 min via Rampura, Kawran Bazar | 26.4 km | 14 / 9 |
| Mirpur 10 → Motijheel | 13.6 km via Farmgate, Shahbag | same route, 63 min | 13.6 km | 16 / 8 |
| Mohammadpur → Badda | 11.6 km via Farmgate, Mohakhali | 43 min via Kawran Bazar, Rampura | 30.0 km | 14 / 6 |
