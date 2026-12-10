# data

Map data for the route finder.

| File | Columns | Description |
|---|---|---|
| `places.csv` | `name, lat, lon` | One row per place, with approximate coordinates |
| `roads.csv` | `from, to, distance_km, time_min, road, type` | One row per road; roads are two-way. `type` is `highway`, `main` or `busy` |

| `traffic.csv` | `scenario, from, to, time_factor` | Traffic scenarios: each listed road's time is multiplied by `time_factor` (at least 1) |

Place names must be spelled exactly the same in all files.

Traffic scenarios:

- `office_rush`: Airport Road, Tejgaon, Farmgate and Rokeya Sarani at office hours
- `hatirjheel_jam`: both Hatirjheel links three times slower
- `old_dhaka_rush`: DIT Road, Motijheel, Shahbag and New Market
