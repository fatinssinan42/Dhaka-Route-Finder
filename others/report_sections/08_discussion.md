<!-- Owner: Abdullah Al Galib -->

# VIII. Discussion and Limitations

The results match the theory from the course: costs matter (BFS is often wrong), UCS is optimal, and a good admissible heuristic lets A* find the same optimal route with much less search. The project also shows that the "best" route is not a single answer: it depends on the objective, on traffic and on the places the traveller wants to avoid.

The main limitations are in the data. The distances and times are estimates built from straight-line distances, detour factors and typical speeds, not measured trips, so individual routes may differ from real driving. The map has only 18 places, which is enough to show the behaviour of the algorithms but too small for A* to win on run time. Traffic is modelled with fixed scenarios rather than live data, and one-way roads, U-turn restrictions and time-dependent traffic are not modelled.

Future work could load a larger road network (for example from OpenStreetMap), use measured or live travel times, model time of day, and compare further heuristics such as landmark-based (ALT) heuristics, which stay admissible but are much tighter than the straight-line estimate for time.
