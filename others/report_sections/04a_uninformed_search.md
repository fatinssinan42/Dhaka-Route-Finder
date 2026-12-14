<!-- Owner: Pakeezah Tajwar Wafa -->

# IV. Search Algorithms

All three algorithms share one interface: they take the graph, the start, the goal and the objective, and return the path, its cost and statistics (nodes expanded, the order of expansion, the largest frontier size and the run time).

## A. Breadth-First Search

BFS expands the shallowest place first using a FIFO queue, and tests for the goal when a place is generated. It finds the route with the fewest roads, which is optimal only if every road costs the same [3]. We keep it as a baseline that shows what happens when an agent ignores costs.

## B. Uniform Cost Search

UCS keeps a priority queue ordered by the path cost g(n) and always expands the cheapest place [1]. It is optimal when costs are non-negative. Two details matter. First, the goal must be tested when a place is *removed* from the queue, not when it is added: a more expensive path to the goal is often found first. Second, a place may enter the queue several times; we keep the best known cost of each place and skip outdated entries. Ties are broken in insertion order with a counter, so results are repeatable.

We checked our understanding with a hand trace on five places: Gulshan 1 (G), Mohakhali (M), Farmgate (F), Kawran Bazar (K) and Dhanmondi 27 (D). UCS expands G, M, K and F; the path to D through K (8.3 km) is found first but is replaced by the cheaper path through F (7.7 km) before D leaves the queue. BFS stops at the first path it generates, G-K-D, which uses fewer roads but is 0.6 km longer. Our unit tests reproduce this trace exactly.
