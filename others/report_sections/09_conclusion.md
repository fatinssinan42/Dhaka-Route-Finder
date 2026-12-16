<!-- Owner: Fatin Sadab Sinan -->

# IX. Conclusion

We built Dhaka Route Finder, a working route planner for 18 places of Dhaka that finds the shortest or the fastest route with BFS, UCS and A*, handles traffic and places to avoid, and explains its routes as directions. Experiments on all 306 start-goal pairs confirmed the course theory in practice: UCS and A* are always optimal and agree with an independent implementation, BFS is wrong for more than a third of the pairs, and the admissible straight-line heuristic lets A* expand 36-53% fewer places. The weighted-A* study showed the price of an overestimating heuristic, and for one route in four the shortest and the fastest route differ, which is the central lesson of the Gulshan-to-Dhanmondi example that started the project.
