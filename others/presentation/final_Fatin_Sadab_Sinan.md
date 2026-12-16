# Final presentation (class 24): Fatin's part

**Slide 5, "A*: admissible heuristics" (90 s).**
- f(n) = g(n) + h(n), which the notes show as UCS on modified costs C0 + h(s2) − h(s1).
- Distance heuristic: haversine straight-line distance; no road is shorter, so it is admissible.
- Time heuristic: the same distance at the fastest road speed on the map; no route is faster.
- Both are consistent, so A* never re-expands a place; we also checked h(n) ≤ true cost for every place and goal.

**Slide 6, "The program" (60 s).**
- main.py: menu or command-line options; shortest or fastest; traffic; places to avoid.
- Prints a comparison of BFS, UCS and A*, step-by-step directions, and re-planning advice under traffic.
- Then play the one-minute demo video from GitHub.

**Slide 10, "What if the heuristic overestimates?" (60 s).**
- Weighted A*: f = g + w·h. Up to w = 1 always optimal; at w = 3 only about 81% of routes are optimal, up to 48% worse.
- Fewer expansions are not worth a wrong route, so we keep w = 1.

Likely questions
- *Admissible vs consistent?* Admissible: never overestimates. Consistent: h(n) ≤ c(n, m) + h(m) for every road; consistency implies admissibility.
- *Why compute v_max from the data?* So the heuristic stays admissible when the data or traffic changes.
