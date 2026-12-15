<!-- Owner: Nawrose Naomi -->

# VI. Experimental Setup

We ran every algorithm on all 306 ordered pairs of different places, for both objectives on the normal map and for the time objective under each traffic scenario: 4,590 searches in total. For every search we recorded the path cost, the number of roads, the nodes expanded, the largest frontier size and the run time. Because one search on an 18-place map takes only microseconds, each search was repeated seven times and the median time was kept. A separate study ran weighted A* with w ∈ {0, 0.5, 1, 1.5, 2, 3} on all pairs and compared each route with the optimal one.

We use nodes expanded as the main measure of search effort, because it does not depend on the computer, and report run time separately. All experiments are reproducible with python -m support.experiments and python -m support.heuristic_study, and the raw results are stored as CSV files in others/results/.
