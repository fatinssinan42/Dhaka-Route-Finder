# Update presentation (class 12): Fatin's part

Slide 1, title (about 30 seconds)

- Introduce everyone by full name: Abdullah Al Galib, Pakeezah Tajwar Wafa, Fatin Sadab Sinan, Nawrose Naomi.
- One line: we find the shortest or fastest route between places in Dhaka with BFS, UCS and A*.

Slide 5, "A*" (about 50 seconds)

- A* expands the smallest f(n) = g(n) + h(n); the notes show it as UCS on modified costs.
- Distance heuristic: the straight-line distance, never longer than any road route.
- Time heuristic: that distance driven at the fastest speed on the map, so it never overestimates either.
- Result: the same optimal cost as UCS for all 306 pairs, with 53% fewer places expanded.

Likely questions

- *What does admissible mean?* h never overestimates the true remaining cost; then A* is optimal.
- *Why divide by the maximum speed?* An average speed could overestimate time and break optimality.
