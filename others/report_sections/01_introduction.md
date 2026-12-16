<!-- Owner: Fatin Sadab Sinan -->

@abstract Finding a good route across Dhaka depends on what the traveller wants: the shortest distance or the shortest time. We model 18 well-known places and 30 main roads of Dhaka as a weighted graph in which every road carries both a distance and a typical travel time, and we solve the route-finding problem with three search algorithms from the course: Breadth-First Search (BFS), Uniform Cost Search (UCS) and A* search with an admissible straight-line heuristic. The program also handles traffic scenarios, re-planning and "avoid this area" requests. Over all 306 start-goal pairs, UCS and A* always return the optimal route, verified against an independent implementation, while BFS returns a worse route in 35-39% of pairs. A* expands 53% fewer places than UCS for distance and 36% fewer for time. For a quarter of all pairs the shortest and the fastest route differ, and a weighted-A* study shows how overestimating heuristics trade optimality for speed.

# I. Introduction

The search lecture of our course opens with a familiar question: how should someone in Gulshan travel to Dhanmondi [1]? The answer depends on the objective. The shortest route may run through busy roads, while a longer route over a fast road may arrive sooner. An empty road may look like a good first choice yet lead into a jam later. Good decisions must therefore consider the whole sequence of actions, which is exactly what state-based search does.

Our project, *Dhaka Route Finder*, turns this example into a working program. Its goals are to:

- model a part of Dhaka as a search problem with two cost functions, distance and time;
- implement BFS, UCS and A* from scratch and verify that they are correct;
- compare the algorithms on every pair of places: route quality, nodes expanded, frontier size and run time;
- show how the best route changes with the objective, with traffic and with places to avoid;
- study how the A* heuristic affects both speed and optimality.

Route finding is one of the classic applications of search. Dijkstra's algorithm [5] finds least-cost paths and is equivalent to UCS run to completion; A* [4] adds a heuristic to focus the search on the goal, and weighted A* [6] trades optimality for speed. Navigation services build on the same ideas with much larger graphs and live traffic. Our project applies these textbook algorithms [3] to a small, familiar map where every result can be checked by hand.

The rest of this report is organised as follows. Section II formulates the problem and Section III describes the map data. Section IV presents the three algorithms and the heuristics. Section V describes the implementation and Section VI the experimental setup. Section VII reports the results, Section VIII discusses limitations, and Section IX concludes.
