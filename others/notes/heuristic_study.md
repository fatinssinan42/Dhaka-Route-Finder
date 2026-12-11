# Heuristic study (Week 6)

Owner: Fatin Sadab Sinan

## Question

How much does the heuristic help A*, and what happens if we make it "greedier" than admissible?

Weighted A* expands the node with the smallest f(n) = g(n) + w * h(n):

- w = 0: no heuristic, the same as UCS
- w = 1: normal A* with the admissible straight-line heuristic (optimal)
- w > 1: w * h can overestimate, so A* may return a longer route, but it usually expands fewer nodes

Run: `python -m support.heuristic_study` (all 306 pairs, both objectives; results in `others/results/heuristic_study.csv`).

## Results

| Objective | w | Avg. nodes expanded | Optimal routes | Avg. extra cost | Worst extra cost |
|---|---|---|---|---|---|
| distance | 0 (UCS) | 9.00 | 100% | 0% | 0% |
| distance | 0.5 | 6.62 | 100% | 0% | 0% |
| distance | 1 (A*) | 4.26 | 100% | 0% | 0% |
| distance | 1.5 | 2.95 | 98.4% | 0.05% | 6.6% |
| distance | 2 | 2.81 | 89.2% | 0.83% | 25.0% |
| distance | 3 | 2.76 | 80.7% | 1.94% | 40.6% |
| time | 0 (UCS) | 9.00 | 100% | 0% | 0% |
| time | 0.5 | 7.36 | 100% | 0% | 0% |
| time | 1 (A*) | 5.74 | 100% | 0% | 0% |
| time | 1.5 | 4.43 | 100% | 0% | 0% |
| time | 2 | 3.57 | 96.1% | 0.27% | 25.6% |
| time | 3 | 2.87 | 82.0% | 2.56% | 48.3% |

## What we learned

1. **The heuristic halves the work.** Normal A* (w = 1) expands 4.26 places per search for distance against 9.00 for UCS, a 53% saving, and still finds the optimal route every time.
2. **The time heuristic is weaker.** For time A* saves 36% (5.74 vs 9.00). The time heuristic divides distance by the fastest speed on the map (30 km/h on highways), which underestimates a lot on slow roads.
3. **Overestimating breaks optimality.** From w = 1.5 (distance) or w = 2 (time) some routes are no longer optimal; with w = 3 about one route in five is longer, up to 41% (distance) or 48% (time) longer.
4. **Because the time heuristic is weaker, it can be scaled up more** (w = 1.5 is still always optimal for time), This observation is specific to the tested map and does not establish that the weighted heuristic is admissible in general.

For a route finder, a wrong route is worse than a few extra microseconds, so we keep w = 1.
