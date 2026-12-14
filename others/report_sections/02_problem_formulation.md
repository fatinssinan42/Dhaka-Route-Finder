<!-- Owner: Pakeezah Tajwar Wafa -->

# II. Problem Formulation

Route finding is a state-based search problem: instead of producing one output, the agent chooses a sequence of actions whose consequences build on each other [1], [3]. Table I gives the formulation we use throughout the project.

Table: Search Problem Formulation
| Component | Definition |
|---|---|
| State | The place where the traveller currently is (one of 18) |
| Start state | The place chosen by the user |
| Actions | Drive along a road to a neighbouring place |
| Cost | Road distance (km) or travel time (min) |
| Goal test | The current place is the destination |
| Solution | A path from start to goal with minimum total cost |

The map is an undirected weighted graph G = (V, E) with |V| = 18 places and |E| = 30 roads. Each road e has two non-negative costs, a distance d(e) and a time t(e). The user's *objective* selects which one is minimised:

$$ cost(path) = Σ c(e) over the roads e in the path,  c ∈ {d, t} $$ (1)

Because both costs are positive, the cheapest path never contains a cycle, and every place is visited at most once on an optimal route. Traffic and "avoid this area" requests do not change the formulation: traffic multiplies some time costs, and avoiding a place removes it and its roads from G before the search starts.
