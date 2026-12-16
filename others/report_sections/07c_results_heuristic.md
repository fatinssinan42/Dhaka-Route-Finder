<!-- Owner: Fatin Sadab Sinan -->

## C. The Role of the Heuristic

Table XII and Fig. 8 show the weighted-A* study. Raising w from 0 (UCS) to 1 (A*) halves the expansions for distance (9.00 to 4.26) with no loss of optimality. Beyond w = 1 the heuristic may overestimate. The tested weights reduce average expansions further and can return higher-cost routes. With w = 3 only 80.7% (distance) and 82.0% (time) of routes are optimal, and the worst route is 41% longer or 48% slower than necessary. For time, w = 1.5 matched the optimal cost for every tested pair on this graph. This result does not establish admissibility in general. For a route finder a wrong route costs far more than a few microseconds, so we keep w = 1.

Table: Weighted A* over All 306 Pairs
| Obj. | w | Expanded | Optimal | Avg. extra | Worst |
|---|---|---|---|---|---|
| dist. | 0 (UCS) | 9.00 | 100% | 0% | 0% |
| dist. | 1 (A*) | 4.26 | 100% | 0% | 0% |
| dist. | 1.5 | 2.95 | 98.4% | 0.05% | 6.6% |
| dist. | 2 | 2.81 | 89.2% | 0.83% | 25.0% |
| dist. | 3 | 2.76 | 80.7% | 1.94% | 40.6% |
| time | 0 (UCS) | 9.00 | 100% | 0% | 0% |
| time | 1 (A*) | 5.74 | 100% | 0% | 0% |
| time | 1.5 | 4.43 | 100% | 0% | 0% |
| time | 2 | 3.57 | 96.1% | 0.27% | 25.6% |
| time | 3 | 2.87 | 82.0% | 2.56% | 48.3% |

![Fig. 8. Weighted A*: nodes expanded (left) and share of optimal routes (right) as the heuristic weight grows.](../figures/heuristic_weights.png)
