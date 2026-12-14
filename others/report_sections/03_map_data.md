<!-- Owner: Abdullah Al Galib -->

# III. Map Data

## A. Places and Roads

We selected 18 places that are well known, spread across the city and connected by main roads: Uttara, Airport, Bashundhara R/A (where NSU is located), Banani, Gulshan 1, Badda, Mohakhali, Mirpur 10, Agargaon, Farmgate, Kawran Bazar, Mohammadpur, Dhanmondi 27, Shahbag, New Market, Rampura, Malibagh and Motijheel. Each place has approximate coordinates (three decimals, about 100 m) read from Google Maps [9] (Table II). The 30 roads follow the main corridors of the city, such as Airport Road, Pragati Sarani, Hatirjheel Road, Bijoy Sarani, Begum Rokeya Sarani and Mirpur Road (Fig. 1). The average place has 3.3 roads, so the branching factor of the search is about 3.

![Fig. 1. The map. Each place is drawn at its real longitude and latitude; line style shows the road type.](others/figures/map_overview.png)

Table: The 18 Places (Approximate Coordinates)
| Place | Lat. (°N) | Lon. (°E) | Roads |
|---|---|---|---|
| Uttara | 23.876 | 90.380 | 2 |
| Airport | 23.851 | 90.408 | 4 |
| Bashundhara R/A | 23.819 | 90.453 | 2 |
| Mirpur 10 | 23.807 | 90.369 | 4 |
| Banani | 23.794 | 90.407 | 3 |
| Gulshan 1 | 23.781 | 90.417 | 4 |
| Badda | 23.781 | 90.427 | 3 |
| Mohakhali | 23.778 | 90.400 | 4 |
| Agargaon | 23.778 | 90.380 | 3 |
| Mohammadpur | 23.766 | 90.359 | 3 |
| Rampura | 23.761 | 90.421 | 3 |
| Farmgate | 23.758 | 90.390 | 5 |
| Dhanmondi 27 | 23.756 | 90.375 | 4 |
| Kawran Bazar | 23.751 | 90.393 | 6 |
| Malibagh | 23.749 | 90.414 | 3 |
| Shahbag | 23.739 | 90.396 | 3 |
| New Market | 23.733 | 90.385 | 2 |
| Motijheel | 23.733 | 90.417 | 2 |

Kawran Bazar (6 roads) and Farmgate (5) are the hubs of the map, so many routes pass through them; this is also why traffic around Farmgate affects so many trips.

## B. Costs

Each road stores a distance and an off-peak driving time. Distances were estimated as the straight-line distance multiplied by a detour factor between 1.25 and 1.45, which reflects that roads are never straight. Times come from the road type (Table III) plus two minutes for junctions. The map has 7 highway, 13 main and 10 busy roads. Because highways are faster per kilometre, the fastest route often uses a longer highway, which is what makes the two objectives differ.

Table: Road Types and Off-Peak Speeds
| Type | Example | Roads | Speed |
|---|---|---|---|
| highway | Airport Road, Hatirjheel | 7 | 30 km/h |
| main | Bijoy Sarani, Panthapath | 13 | 18 km/h |
| busy | Kazi Nazrul Islam Ave., DIT Road | 10 | 12 km/h |

## C. Data Checks

The loader validates the data every time it runs: all costs are positive (UCS requires non-negative costs [1]); no road is shorter than the straight line between its ends, which keeps the A* distance heuristic admissible; every place is reachable from every other place; and every road refers to a known place. The map is also robust: removing any single place still leaves all other places connected.

## D. Traffic Scenarios

Three scenarios slow selected roads by multiplying their time (Table IV). A factor is never below 1, so traffic can only slow roads down; distances are unchanged, so only the fastest route is affected.

Table: Traffic Scenarios
| Scenario | Roads slowed | Factor |
|---|---|---|
| office_rush | Airport Rd., Tejgaon, Kazi Nazrul Islam Ave., Rokeya Sarani | 1.8-2.5 |
| hatirjheel_jam | Both Hatirjheel links | 3.0 |
| old_dhaka_rush | DIT Rd., Topkhana Rd., Nilkhet Rd., Mirpur Rd. (south) | 2.0-2.5 |
