<!-- Owner: Fatin Sadab Sinan -->

## C. A* Search

A* expands the place with the smallest f(n) = g(n) + h(n), where h(n) estimates the remaining cost to the goal [4]. The course notes present it as UCS on modified edge costs [1]:

$$ C(s₁→s₂) = C₀(s₁→s₂) + h(s₂) − h(s₁) $$ (2)

A* is optimal when h never overestimates the true remaining cost (h is admissible) [3], [4].

**Distance heuristic.** We use the great-circle (haversine) distance from a place to the goal [10], with R = 6371 km:

$$ h_d = 2R·asin√(sin²(Δφ/2) + cos φ₁ cos φ₂ sin²(Δλ/2)) $$ (3)

No road is shorter than the straight line between its ends (Section III-C), so no route is shorter than h_d and the heuristic is admissible.

**Time heuristic.** A distance is not a time, so we convert it with the highest speed on any road:

$$ h_t(n) = h_d(n) / v_max ,   v_max = max over roads of d(e) / t(e) $$ (4)

No route can be faster than driving the straight line at the fastest speed on the map, so h_t is admissible. Because v_max is computed from the graph itself, the heuristic remains admissible when the data or the traffic changes: traffic only lowers speeds, so v_max can only fall or stay the same.

Both heuristics are also *consistent*: for every road from n to m, h(n) ≤ c(n, m) + h(m). For distance this is the triangle inequality of straight-line distances, since every road is at least as long as the straight line between its ends; dividing by the constant v_max keeps it true for time. With a consistent heuristic every modified cost in (2) is non-negative, so A* behaves like UCS on the modified graph and never needs to re-expand a place.

We verified admissibility directly: for every goal and every place, h(n) is at most the true cost found by UCS, for both objectives. Example: Gulshan 1 to Dhanmondi 27 is 5.1 km in a straight line, against 7.7 km on the shortest route.

Our implementation follows the pseudocode below. Each queue entry carries a tie-breaking counter, and entries made obsolete by a cheaper path are skipped when they are popped:

```
frontier ← {(h(start), start)};  g(start) ← 0
while frontier is not empty:
    (f, n) ← pop the entry with the smallest f
    if g(n) is older than the best known: continue
    if n = goal: return path(n), g(n)
    for each neighbour m of n:
        g' ← g(n) + cost(n, m)
        if g' < g(m):
            g(m) ← g';  parent(m) ← n
            push (g' + h(m), m)
return failure
```

**Weighted A*.** To study the role of the heuristic we also implemented weighted A*, which expands the smallest g(n) + w·h(n) [6]. For w = 0 it is UCS; for w > 1, w·h may overestimate, so optimality is no longer guaranteed, but fewer places are usually expanded.
