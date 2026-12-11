# Results analysis (Week 6)

Owner: Pakeezah Tajwar Wafa

Command: `python -m support.experiments --repeats 7`
Data: `others/results/all_pairs.csv` (4,590 runs) and `others/results/summary.csv`.
Every algorithm was run on all 306 ordered pairs of different places, for both objectives on the normal map and for time under each traffic scenario. Run times are the median of 7 runs.

## Averages per search (normal map)

| Objective | Algorithm | Avg. cost | Avg. roads | Avg. nodes expanded | Avg. time (ms) |
|---|---|---|---|---|---|
| distance | BFS | 10.38 km | 2.49 | 5.54 | 0.003 |
| distance | UCS | 8.95 km | 2.73 | 9.00 | 0.008 |
| distance | A* | 8.95 km | 2.73 | 4.26 | 0.014 |
| time | BFS | 37.62 min | 2.49 | 5.54 | 0.003 |
| time | UCS | 32.50 min | 2.68 | 9.00 | 0.008 |
| time | A* | 32.50 min | 2.68 | 5.74 | 0.017 |

## Findings

1. **UCS and A* always agree on the cost.** Both are optimal, and the cross-check against networkx confirms every one of their costs.
2. **BFS is often wrong.** It ignores costs, so it picks the route with the fewest roads. It was more expensive than the optimal route in 119 of 306 pairs for distance (38.9%) and 108 for time (35.3%). When it is wrong, the route is on average 35% longer, and in the worst case 159% longer (distance) or 139% slower (time). On average BFS routes use fewer roads (2.49 vs 2.73), exactly as the theory predicts.
3. **A* does much less work than UCS.** It expanded fewer places in 284 of 306 pairs for distance and 279 for time, and never more. On average it expands 53% fewer places for distance and 36% fewer for time.
4. **But A* is not faster in milliseconds on this map.** Each A* expansion computes a haversine distance, which costs more than the few expansions it saves on an 18-place map. A* would win on run time on a much larger map, where the saved expansions matter more than the cost of the heuristic. We report this honestly instead of claiming A* is always faster.
5. **Shortest is not fastest.** For 78 of 306 pairs (25%) the shortest route and the fastest route are different, which is the main idea of the project.

## Traffic scenarios (time objective, UCS / A*)

| Scenario | Avg. fastest time | Change vs normal | Pairs whose fastest route changes |
|---|---|---|---|
| none | 32.50 min | | |
| office_rush | 41.39 min | +8.9 min | 113 |
| hatirjheel_jam | 35.47 min | +3.0 min | 74 |
| old_dhaka_rush | 36.41 min | +3.9 min | 34 |

Office rush hits the main north-south corridor (Airport Road, Farmgate), so it affects the most trips. The Hatirjheel jam changes 74 routes but adds only 3 minutes on average, because good alternatives exist through Mohakhali and Farmgate; re-planning recovers most of the delay (for Gulshan 1 to Dhanmondi 27, the old route would take 53 min, the new one 36 min).

A* still expands fewer places than UCS under traffic (6.2 to 6.5 vs 9.0), and its costs stay optimal, because traffic only slows roads down and the heuristic is based on the fastest road.
