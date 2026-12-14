<!-- Owner: Abdullah Al Galib -->

## B. Traffic and Re-planning

Table XI shows the effect of each scenario on the fastest trip (time objective, all 306 pairs).

Table: Effect of Traffic on the Fastest Trip
| Scenario | Avg. time | Change | Routes changed |
|---|---|---|---|
| none | 32.50 min | | |
| hatirjheel_jam | 35.47 min | +3.0 min | 74 |
| old_dhaka_rush | 36.41 min | +3.9 min | 34 |
| office_rush | 41.39 min | +8.9 min | 113 |

![Fig. 6. Average fastest trip time over all 306 pairs, without traffic and in each scenario.](others/figures/traffic_impact.png)

Office rush hits the main north-south corridor, so it slows the most trips and changes the most routes (Fig. 6). The Hatirjheel jam changes 74 routes but adds only 3 minutes on average, because good alternatives exist through Mohakhali and Farmgate. Re-planning recovers most of the delay: from Gulshan 1 to Dhanmondi 27 the usual route would now take 53 min, while the re-planned route via Mohakhali takes 36 min, saving 17 min (Fig. 7). A* remains optimal under every scenario and still expands fewer places than UCS (6.2-6.5 vs 9.0).

![Fig. 7. Gulshan 1 to Dhanmondi 27, fastest route with normal traffic (left) and with a Hatirjheel jam (right).](others/figures/showcase_replan.png)

**Avoiding places.** Because the map stays connected after removing any single place, every "avoid" request with one place still has a route. For example, avoiding Banani and Gulshan 1 on the way from Uttara to Motijheel costs only 0.1 km extra (24.5 km instead of 24.4 km): the route switches to the western corridor through Mirpur 10, Agargaon, Farmgate and Kawran Bazar.
