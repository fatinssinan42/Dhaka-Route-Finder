# One-minute demo video: script

Owner: Nawrose Naomi

The course needs a one-minute screen recording of the program running, from the user's point of view. Record it with the Windows Game Bar (Win + G, then the record button) or OBS, at 1920 x 1080, and save it as `others/demo_video.mp4`.

Before recording: open a terminal in the repository folder, make the font large (Ctrl + mouse wheel), run `pip install -r requirements.txt`, and close other windows.

| Time | On screen | What to type / do | Caption or voice-over |
|---|---|---|---|
| 0:00-0:05 | Terminal | — | "Dhaka Route Finder, Group 9: shortest and fastest routes with BFS, UCS and A*." |
| 0:05-0:20 | Menu | `python main.py`, then pick Gulshan 1, Dhanmondi 27, distance, no traffic, no avoid, y | "The menu asks for the start, the destination and what matters most." |
| 0:20-0:28 | Results table and directions | scroll slowly | "All three algorithms run. UCS and A* find the 7.7 km route; A* expands fewer places." |
| 0:28-0:36 | Saved map | open `others/figures/route_Gulshan_1_to_Dhanmondi_27_distance.png` | "The route on the map; orange places were expanded by the search." |
| 0:36-0:46 | Terminal | `python main.py --start "Gulshan 1" --goal "Dhanmondi 27" --objective time` | "The fastest route is different: 25 minutes over Hatirjheel Road." |
| 0:46-0:56 | Terminal | `python main.py --start "Gulshan 1" --goal "Dhanmondi 27" --objective time --traffic hatirjheel_jam` | "With a Hatirjheel jam the program re-plans and saves 17 minutes." |
| 0:56-1:00 | Terminal | — | "Thank you. Group 9." |

Tips: practise once without recording; keep each command on screen for at least three seconds; trim the start and end in the Photos app so the video is about 60 seconds.
