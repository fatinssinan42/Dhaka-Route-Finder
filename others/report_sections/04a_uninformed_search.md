<!-- Owner: Pakeezah Tajwar Wafa -->

# IV. Search Algorithms

All three algorithms share one interface: they take the graph, the start, the goal and the objective, and return the path, its cost and statistics (nodes expanded, the order of expansion, the largest frontier size and the run time). Table V compares their main properties.

Table: Properties of the Three Algorithms
| Algorithm | Frontier | Optimal? | Worst-case time |
|---|---|---|---|
| BFS | FIFO queue | Only if all costs are equal | O(b^d) |
| UCS | Priority queue on g(n) | Yes, if costs ≥ ε > 0 | O(b^(1+⌊C*/ε⌋)) |
| A* | Priority queue on g(n)+h(n) | Yes, if h is admissible | Depends on h; at most UCS if h is consistent |

Here b is the branching factor, d the depth of the shallowest goal, C* the optimal cost and ε the smallest road cost [3].

## A. Breadth-First Search

BFS expands the shallowest place first using a FIFO queue, and tests for the goal when a place is generated. It finds the route with the fewest roads, which is optimal only if every road costs the same [3]. We keep it as a baseline that shows what happens when an agent ignores costs.

## B. Uniform Cost Search

UCS keeps a priority queue ordered by the path cost g(n) and always expands the cheapest place [1]. It is optimal when costs are non-negative. Two details matter. First, the goal must be tested when a place is *removed* from the queue, not when it is added: a more expensive path to the goal is often found first. Second, a place may enter the queue several times; we keep the best known cost of each place and skip outdated entries. Ties are broken in insertion order with a counter, so results are repeatable.

We checked our understanding with a hand trace on five places: Gulshan 1 (G), Mohakhali (M), Farmgate (F), Kawran Bazar (K) and Dhanmondi 27 (D). UCS expands G, M, K and F (Table VI); the path to D through K (8.3 km) is found first but is replaced by the cheaper path through F (7.7 km) before D leaves the queue. BFS stops at the first path it generates, G-K-D, which uses fewer roads but is 0.6 km longer. Our unit tests reproduce this trace exactly.

Table: UCS Hand Trace from G to D (Draft Distances, km)
| Step | Expanded | Frontier after the step |
|---|---|---|
| 1 | G (0) | M (2.5), K (5.5) |
| 2 | M (2.5) | K (5.5), F (5.5) |
| 3 | K (5.5) | F (5.5), D (8.3) |
| 4 | F (5.5) | D (7.7): cheaper path replaces 8.3 |
| 5 | D (7.7) | goal removed from the queue: stop |
