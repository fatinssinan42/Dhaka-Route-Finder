"""Interactive web map of the route finder, saved as a single HTML file.

Every start-goal pair is solved here with our own BFS, UCS and A* for both
objectives and every traffic scenario; the page only draws the stored results
on a map drawn in SVG, so it needs no Python server and works offline.
When the computer is online, OpenStreetMap street tiles are shown underneath.

    python -m support.webmap                 # writes others/web_map.html
    python main.py --start "Uttara" --goal "Motijheel" --web   # opens one route

Open the file in any browser.
"""

import json
from pathlib import Path

from support.astar import astar
from support.graph import apply_traffic, load_map, load_road_info, load_traffic
from support.search import bfs, ucs
from support.visualize import LABEL_SIDE

OUT_FILE = Path(__file__).resolve().parent.parent / "others" / "web_map.html"
OBJECTIVES = ("distance", "time")
# the web map draws bigger start/goal dots, so a few labels need another side
WEB_LABEL_SIDE = {"Gulshan 1": "above", "Mohakhali": "above", "Agargaon": "left"}
ALGORITHMS = ("bfs", "ucs", "astar")


def _solve(name, graph, coords, start, goal, objective):
    if name == "astar":
        return astar(graph, coords, start, goal, objective)
    return (bfs if name == "bfs" else ucs)(graph, start, goal, objective)


def build_data(graph, coords, road_info, traffic):
    """Return everything the page needs as plain JSON-ready data.

    results[scenario][objective]["i-j"][algorithm] = [path, cost, expanded, max_frontier, expanded_order]
    where places are given by their index in data["places"].
    """
    places = sorted(graph)
    idx = {p: i for i, p in enumerate(places)}
    roads = []
    for a in places:
        for b, (km, mins) in graph[a].items():
            if idx[a] < idx[b]:
                info = road_info.get(frozenset((a, b)), {})
                roads.append([idx[a], idx[b], km, mins, info.get("road", ""), info.get("type", "main")])
    scenarios = {"none": {}, **traffic}
    results = {}
    for name, factors in scenarios.items():
        g = apply_traffic(graph, factors) if factors else graph
        results[name] = {}
        for objective in OBJECTIVES:
            table = results[name][objective] = {}
            for s in places:
                for t in places:
                    if s == t:
                        continue
                    entry = {}
                    for alg in ALGORITHMS:
                        path, cost, stats = _solve(alg, g, coords, s, t, objective)
                        entry[alg] = [[idx[p] for p in path] if path else None,
                                      round(cost, 2) if path else None, stats["expanded"],
                                      stats["max_frontier"], [idx[p] for p in stats["expanded_order"]]]
                    table[f"{idx[s]}-{idx[t]}"] = entry
    return {
        "places": places,
        "coords": [list(coords[p]) for p in places],
        "roads": roads,
        "traffic": {name: [[idx[a], idx[b], f] for a, b, f in ((*tuple(r), f) for r, f in factors.items())]
                    for name, factors in traffic.items()},
        "label_side": {**LABEL_SIDE, **WEB_LABEL_SIDE},
        "results": results,
    }


def write_html(data, path=OUT_FILE):
    """Write the page with the data embedded and return its path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    blob = json.dumps(data, separators=(",", ":")).replace("</", "<\\/")
    path.write_text(TEMPLATE.replace("/*DATA*/null", blob), encoding="utf-8")
    return path


def selection_hash(start, goal, objective="distance", traffic=None):
    """URL fragment that opens the page on one route, e.g. '#from=Uttara&to=Motijheel&obj=time'."""
    from urllib.parse import urlencode, quote
    query = {"from": start, "to": goal, "obj": objective, "traffic": traffic or "none"}
    return "#" + urlencode(query, quote_via=quote)


def main():
    graph, coords = load_map()
    data = build_data(graph, coords, load_road_info(), load_traffic())
    out = write_html(data)
    print(f"Web map saved to {out} ({out.stat().st_size // 1024} KB). Open it in a browser.")


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dhaka Route Finder</title>
<style>
:root {
  --bg: #eef2f5; --panel: rgba(255,255,255,0.95); --text: #14202b; --muted: #5b6875; --line: #e1e6ec;
  --chip: #f2f5f8; --accent: #0f766e; --accent-soft: #e3f3f0; --shadow: 0 10px 30px rgba(20,32,43,0.16);
  --bfs: #8b5cf6; --ucs: #2563eb; --astar: #0f766e; --start: #16a34a; --goal: #dc2626; --explored: #f59e0b;
  --road: #9aa8b6; --highway: #4b5b6b; --jam: #f97316; --node: #ffffff; --nodeline: #334155; --halo: #ffffff; --label: #1d2833;
}
@media (prefers-color-scheme: dark) {
  :root { --bg: #11171d; --panel: rgba(22,28,35,0.95); --text: #e8edf2; --muted: #9aa7b4; --line: #2a333d;
    --chip: #1d252d; --accent: #2dd4bf; --accent-soft: #123532; --shadow: 0 10px 30px rgba(0,0,0,0.5);
    --astar: #2dd4bf; --ucs: #60a5fa; --bfs: #a78bfa; --road: #5d6b79; --highway: #9fb0c1; --node: #1d252d;
    --nodeline: #cbd5e1; --halo: #11171d; --label: #e8edf2; }
}
* { box-sizing: border-box; }
html, body { margin: 0; height: 100%; overflow: hidden; background: var(--bg); color: var(--text);
  font: 14px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
svg#map { position: fixed; inset: 0; width: 100%; height: 100%; cursor: grab; touch-action: none; user-select: none; }
svg#map.drag { cursor: grabbing; }
#tiles image { opacity: 0; transition: opacity .3s; }
#tiles image.ok { opacity: 1; }
.place { cursor: pointer; }
.place text { font-size: 12px; font-weight: 600; fill: var(--label); paint-order: stroke; stroke: var(--halo); stroke-width: 4px; stroke-linejoin: round; }
.place:hover circle { stroke-width: 3; }
.panel { position: fixed; z-index: 10; top: 16px; left: 16px; bottom: 16px; width: 370px; display: flex; flex-direction: column;
  background: var(--panel); backdrop-filter: blur(8px); border: 1px solid var(--line); border-radius: 16px; box-shadow: var(--shadow); overflow: hidden; }
.head { padding: 18px 20px 12px; border-bottom: 1px solid var(--line); }
.head h1 { margin: 0; font-size: 20px; letter-spacing: -0.01em; }
.head p { margin: 2px 0 0; color: var(--muted); font-size: 12.5px; }
.scroll { overflow-y: auto; padding: 6px 20px 18px; flex: 1; }
label.small { display: block; font-size: 11.5px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); margin: 12px 0 5px; }
.row { display: flex; gap: 8px; align-items: center; }
select { width: 100%; padding: 8px 10px; border-radius: 10px; border: 1px solid var(--line); background: var(--chip); color: var(--text); font: inherit; }
.dot { width: 10px; height: 10px; border-radius: 50%; flex: none; }
button { font: inherit; color: var(--text); }
button.icon { flex: none; width: 34px; height: 34px; border-radius: 10px; border: 1px solid var(--line); background: var(--chip); cursor: pointer; font-size: 16px; }
.seg { display: flex; background: var(--chip); border-radius: 10px; padding: 3px; border: 1px solid var(--line); }
.seg button { flex: 1; border: 0; background: transparent; color: var(--muted); padding: 7px 6px; border-radius: 8px; font-weight: 600; cursor: pointer; }
.seg button.on { background: var(--panel); color: var(--text); box-shadow: 0 1px 4px rgba(0,0,0,0.15); }
.cards { display: grid; gap: 8px; }
.card { display: grid; grid-template-columns: 12px 34px 1fr auto; gap: 8px; align-items: center; padding: 9px 11px; border-radius: 12px;
  border: 1px solid var(--line); cursor: pointer; background: transparent; text-align: left; }
.card.on { border-color: var(--accent); background: var(--accent-soft); }
.card .cost { font-weight: 700; font-size: 15px; font-variant-numeric: tabular-nums; }
.card .meta { color: var(--muted); font-size: 12px; font-variant-numeric: tabular-nums; }
.badge { font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 999px; background: var(--accent-soft); color: var(--accent); white-space: nowrap; }
.badge.warn { background: #fdecec; color: #b42318; }
.note { margin-top: 12px; padding: 10px 12px; border-radius: 12px; background: var(--chip); font-size: 13px; border-left: 3px solid var(--jam); }
ol.dir { margin: 6px 0 0; padding: 0; list-style: none; counter-reset: s; }
ol.dir li { counter-increment: s; position: relative; padding: 7px 0 7px 32px; border-bottom: 1px dashed var(--line); }
ol.dir li::before { content: counter(s); position: absolute; left: 0; top: 8px; width: 22px; height: 22px; border-radius: 50%;
  background: var(--accent); color: #fff; font-size: 12px; font-weight: 700; display: grid; place-items: center; }
@media (prefers-color-scheme: dark) { ol.dir li::before { color: #0b1f1d; } }
ol.dir li .m { color: var(--muted); font-size: 12px; }
.total { margin-top: 8px; font-weight: 700; }
.actions { display: flex; gap: 8px; margin-top: 14px; }
.actions button { flex: 1; padding: 9px; border-radius: 10px; border: 1px solid var(--line); background: var(--chip); font-weight: 600; cursor: pointer; }
.actions button.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
@media (prefers-color-scheme: dark) { .actions button.primary { color: #0b1f1d; } }
.hint { color: var(--muted); font-size: 12px; margin: 12px 0 0; }
.tools { position: fixed; z-index: 10; top: 16px; right: 16px; display: grid; gap: 6px; }
.tools button { width: 38px; height: 38px; border-radius: 10px; border: 1px solid var(--line); background: var(--panel); box-shadow: var(--shadow); cursor: pointer; font-size: 18px; }
.legend { position: fixed; z-index: 10; right: 16px; bottom: 22px; background: var(--panel); border: 1px solid var(--line); border-radius: 12px;
  padding: 10px 12px; box-shadow: var(--shadow); font-size: 12px; display: grid; gap: 5px; }
.legend i { display: inline-block; width: 26px; height: 0; border-top: 4px solid; vertical-align: middle; margin-right: 6px; }
.legend label { display: flex; align-items: center; gap: 6px; margin-top: 3px; padding-top: 6px; border-top: 1px solid var(--line); cursor: pointer; }
.attr { position: fixed; z-index: 9; right: 4px; bottom: 2px; font-size: 10px; color: var(--muted); }
.attr a { color: inherit; }
@media (max-width: 760px) {
  .panel { top: auto; left: 8px; right: 8px; bottom: 8px; width: auto; height: 50vh; }
  .legend { display: none; } .tools { top: 8px; right: 8px; }
}
</style>
</head>
<body>
<svg id="map" aria-label="Map of the places and roads">
  <rect id="sea" width="100%" height="100%" fill="var(--bg)"></rect>
  <g id="tiles"></g><g id="roads"></g><g id="routes"></g><g id="places"></g>
</svg>
<aside class="panel">
  <div class="head">
    <h1>Dhaka Route Finder</h1>
    <p>BFS, UCS and A* on 18 places and 30 roads · CSE 440, Group 9</p>
  </div>
  <div class="scroll">
    <label class="small" for="from">From</label>
    <div class="row"><span class="dot" style="background:var(--start)"></span><select id="from"></select>
      <button class="icon" id="swap" title="Swap start and destination" aria-label="Swap start and destination">⇅</button></div>
    <label class="small" for="to">To</label>
    <div class="row"><span class="dot" style="background:var(--goal)"></span><select id="to"></select></div>
    <label class="small">I want the</label>
    <div class="seg" id="obj"><button data-v="distance">Shortest route</button><button data-v="time">Fastest route</button></div>
    <label class="small" for="traffic">Traffic</label>
    <select id="traffic"></select>
    <label class="small">Algorithms · click one to show its route</label>
    <div class="cards" id="cards"></div>
    <div id="replan"></div>
    <label class="small">Directions</label>
    <ol class="dir" id="dir"></ol>
    <div class="total" id="total"></div>
    <div class="actions"><button class="primary" id="animate">▶ Watch the search</button><button id="compare">Compare all</button></div>
    <p class="hint">Click a place on the map to make it the destination; shift-click to make it the start. Drag to move the map, scroll to zoom. Orange places were expanded by the selected algorithm, numbered in the order it expanded them.</p>
  </div>
</aside>
<div class="tools">
  <button id="zin" title="Zoom in" aria-label="Zoom in">+</button>
  <button id="zout" title="Zoom out" aria-label="Zoom out">−</button>
  <button id="zfit" title="Fit the whole map" aria-label="Fit the whole map">⤢</button>
</div>
<div class="legend">
  <div><i style="border-color:var(--highway)"></i>highway</div>
  <div><i style="border-color:var(--road);border-top-width:3px"></i>main road</div>
  <div><i style="border-color:var(--road);border-top-style:dashed;border-top-width:3px"></i>busy road</div>
  <div><i style="border-color:var(--jam);border-top-style:dashed"></i>jammed road</div>
  <label><input type="checkbox" id="street" checked> Street map (online)</label>
</div>
<div class="attr" id="attr">Street map: Esri, HERE, Garmin, © OpenStreetMap contributors</div>
<script>
const DATA = /*DATA*/null;
const NAMES = {bfs: "BFS", ucs: "UCS", astar: "A*"};
const TRAFFIC_NAMES = {none: "No traffic (off-peak)", office_rush: "Office rush", hatirjheel_jam: "Hatirjheel jam", old_dhaka_rush: "Old Dhaka rush"};
const UNIT = {distance: "km", time: "min"};
const $ = id => document.getElementById(id);
const P = DATA.places, idx = Object.fromEntries(P.map((p, i) => [p, i]));
const state = {from: idx["Gulshan 1"] ?? 0, to: idx["Dhanmondi 27"] ?? 1, obj: "distance", traffic: "none", alg: "astar", compare: false};

const q = new URLSearchParams(location.hash.slice(1));
if (q.get("from") in idx) state.from = idx[q.get("from")];
if (q.get("to") in idx) state.to = idx[q.get("to")];
if (["distance", "time"].includes(q.get("obj"))) state.obj = q.get("obj");
if (q.get("traffic") in DATA.results) state.traffic = q.get("traffic");

for (const sel of [$("from"), $("to")]) P.forEach((p, i) => sel.add(new Option(p, i)));
Object.keys(DATA.results).forEach(t => $("traffic").add(new Option(TRAFFIC_NAMES[t] || t, t)));

// ---------- data helpers ----------
const jamOf = (i, j) => (DATA.traffic[state.traffic] || []).find(([a, b]) => (a === i && b === j) || (a === j && b === i));
const roadOf = (i, j) => DATA.roads.find(([a, b]) => (a === i && b === j) || (a === j && b === i));
function steps(path, traffic = state.traffic) {
  const jams = DATA.traffic[traffic] || [], out = [];
  for (let k = 0; k + 1 < path.length; k++) {
    const [a, b] = [path[k], path[k + 1]], r = roadOf(a, b);
    const jam = jams.find(([x, y]) => (x === a && y === b) || (x === b && y === a));
    const mins = jam ? Math.round(r[3] * jam[2]) : r[3], last = out[out.length - 1];
    if (last && r[4] && last.road === r[4]) { last.to = b; last.km += r[2]; last.min += mins; }
    else out.push({from: a, to: b, km: r[2], min: mins, road: r[4]});
  }
  return out;
}
const result = alg => DATA.results[state.traffic][state.obj][`${state.from}-${state.to}`][alg];

// ---------- map: Web Mercator projection, pan and zoom ----------
const Z = 13, TS = 256, NS = "http://www.w3.org/2000/svg";
function proj([lat, lon]) {
  const s = TS * 2 ** Z, r = lat * Math.PI / 180;
  return [(lon + 180) / 360 * s, (1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * s];
}
const XY = DATA.coords.map(proj);
const svg = $("map");
let view = {x0: 0, y0: 0, k: 1};
const scr = ([x, y]) => [(x - view.x0) * view.k, (y - view.y0) * view.k];

function fit() {
  const W = innerWidth, H = innerHeight, narrow = W < 760;
  const box = {l: narrow ? 30 : 420, t: 40, r: W - (narrow ? 30 : 60), b: narrow ? H * 0.5 - 30 : H - 40};
  const xs = XY.map(p => p[0]), ys = XY.map(p => p[1]);
  const [minx, maxx, miny, maxy] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  view.k = Math.min((box.r - box.l) / (maxx - minx), (box.b - box.t) / (maxy - miny));
  view.x0 = minx - (box.l + ((box.r - box.l) - (maxx - minx) * view.k) / 2) / view.k;
  view.y0 = miny - (box.t + ((box.b - box.t) - (maxy - miny) * view.k) / 2) / view.k;
  draw();
}
function zoomAt(f, sx = innerWidth / 2, sy = innerHeight / 2) {
  const k = Math.max(0.3, Math.min(view.k * f, 40));
  const wx = view.x0 + sx / view.k, wy = view.y0 + sy / view.k;
  view.k = k; view.x0 = wx - sx / k; view.y0 = wy - sy / k; draw();
}
svg.addEventListener("wheel", e => { e.preventDefault(); zoomAt(Math.exp(-e.deltaY * 0.0015), e.clientX, e.clientY); }, {passive: false});
let drag = null;
svg.addEventListener("pointerdown", e => { if (e.target.closest(".place")) return; drag = {x: e.clientX, y: e.clientY}; svg.classList.add("drag"); svg.setPointerCapture(e.pointerId); });
svg.addEventListener("pointermove", e => { if (!drag) return; view.x0 -= (e.clientX - drag.x) / view.k; view.y0 -= (e.clientY - drag.y) / view.k; drag = {x: e.clientX, y: e.clientY}; draw(); });
svg.addEventListener("pointerup", () => { drag = null; svg.classList.remove("drag"); });
$("zin").onclick = () => zoomAt(1.4); $("zout").onclick = () => zoomAt(1 / 1.4); $("zfit").onclick = fit;
addEventListener("resize", fit);

// street tiles: drawn behind everything; if offline they simply do not appear
const tileCache = new Map(), DARK = matchMedia("(prefers-color-scheme: dark)").matches;
function drawTiles() {
  const g = $("tiles");
  if (!$("street").checked) { g.replaceChildren(); $("attr").style.display = "none"; return; }
  $("attr").style.display = "";
  const tz = Math.max(10, Math.min(16, Math.round(Z + Math.log2(view.k) + (devicePixelRatio > 1 ? 1 : 0))));
  const size = TS * 2 ** (Z - tz);          // tile size in world units
  const x1 = Math.floor(view.x0 / size), x2 = Math.floor((view.x0 + innerWidth / view.k) / size);
  const y1 = Math.floor(view.y0 / size), y2 = Math.floor((view.y0 + innerHeight / view.k) / size);
  const imgs = [];
  if ((x2 - x1 + 1) * (y2 - y1 + 1) > 400) { g.replaceChildren(); return; }
  for (let x = x1; x <= x2; x++) for (let y = y1; y <= y2; y++) {
    const key = `${tz}/${x}/${y}`;
    let im = tileCache.get(key);
    if (!im) {
      im = document.createElementNS(NS, "image");
      im.addEventListener("load", () => im.classList.add("ok"));
      im.addEventListener("error", () => im.remove());
      im.setAttribute("href", `https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/${DARK ? "World_Dark_Gray_Base" : "World_Light_Gray_Base"}/MapServer/tile/${tz}/${y}/${x}`);
      tileCache.set(key, im);
    }
    const [sx, sy] = scr([x * size, y * size]);
    im.setAttribute("x", sx); im.setAttribute("y", sy);
    im.setAttribute("width", size * view.k + 0.5); im.setAttribute("height", size * view.k + 0.5);
    imgs.push(im);
  }
  g.replaceChildren(...imgs);
}
$("street").onchange = draw;

const LABEL = DATA.label_side || {};
function drawRoads() {
  let h = "";
  for (const [a, b, km, mins, road, type] of DATA.roads) {
    const [p, q2] = [scr(XY[a]), scr(XY[b])], jam = jamOf(a, b);
    const cls = jam ? `stroke="var(--jam)" stroke-width="5" stroke-dasharray="9 6"`
      : type === "highway" ? `stroke="var(--highway)" stroke-width="5"`
      : type === "busy" ? `stroke="var(--road)" stroke-width="3" stroke-dasharray="5 6"`
      : `stroke="var(--road)" stroke-width="3"`;
    const t = jam ? `${Math.round(mins * jam[2])} min in traffic (×${jam[2]})` : `${mins} min`;
    h += `<line x1="${p[0]}" y1="${p[1]}" x2="${q2[0]}" y2="${q2[1]}" ${cls} stroke-linecap="round" opacity=".9"><title>${road || "Road"}: ${P[a]} – ${P[b]}\n${km} km · ${t} · ${type} road</title></line>`;
  }
  $("roads").innerHTML = h;
}
function drawRoutes() {
  let h = "";
  const algs = anim ? [] : state.compare ? ["ucs", "bfs", "astar"] : [state.alg];
  const widths = {ucs: 13, astar: 7, bfs: 4};
  for (const alg of algs) {
    const path = result(alg)[0];
    if (!path) continue;
    const pts = path.map(i => scr(XY[i]).join(",")).join(" ");
    const w = state.compare ? widths[alg] : 8;
    h += `<polyline points="${pts}" fill="none" stroke="var(--halo)" stroke-width="${w + 5}" stroke-linejoin="round" stroke-linecap="round" opacity=".9"/>`;
    h += `<polyline points="${pts}" fill="none" stroke="var(--${alg})" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"
      ${state.compare && alg === "bfs" ? 'stroke-dasharray="1 10"' : ""}><title>${NAMES[alg]}</title></polyline>`;
  }
  $("routes").innerHTML = h;
}
function drawPlaces() {
  const order = state.compare ? [] : result(state.alg)[4].slice(0, anim ? anim.k : Infinity);
  const nth = new Map(order.map((p, k) => [p, k + 1]));
  let h = "";
  P.forEach((name, i) => {
    const [x, y] = scr(XY[i]), isS = i === state.from, isG = i === state.to, n = nth.get(i);
    const fill = isS ? "var(--start)" : isG ? "var(--goal)" : n ? "var(--explored)" : "var(--node)";
    const r = isS || isG ? 11 : 7.5, side = LABEL[name] || "right";
    const [lx, ly, anchor] = side === "left" ? [x - r - 6, y + 4, "end"] : side === "below" ? [x, y + r + 15, "middle"]
      : side === "above" ? [x, y - r - 7, "middle"] : [x + r + 6, y + 4, "start"];
    h += `<g class="place" data-i="${i}"><circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${isS || isG ? "#fff" : "var(--nodeline)"}" stroke-width="${isS || isG ? 3 : 1.6}"/>`;
    if (n && !isS && !isG) h += `<text x="${x}" y="${y + 3.6}" text-anchor="middle" style="font-size:9.5px;stroke-width:0;fill:#1d2833">${n}</text>`;
    h += `<text x="${lx}" y="${ly}" text-anchor="${anchor}">${name}</text><title>${name}${n ? ` · expanded #${n}` : ""}</title></g>`;
  });
  $("places").innerHTML = h;
}
$("places").addEventListener("click", e => {
  const g = e.target.closest(".place"); if (!g) return;
  const i = +g.dataset.i;
  if (e.shiftKey) state.from = i; else state.to = i;
  if (state.from === state.to) state.from = (i + 1) % P.length;
  stopAnim(); render();
});
function draw() { drawTiles(); drawRoads(); drawRoutes(); drawPlaces(); }

// ---------- panel ----------
function render() {
  if (state.from === state.to) state.to = (state.from + 1) % P.length;
  $("from").value = state.from; $("to").value = state.to; $("traffic").value = state.traffic;
  document.querySelectorAll("#obj button").forEach(b => b.classList.toggle("on", b.dataset.v === state.obj));
  $("compare").textContent = state.compare ? "Show one route" : "Compare all";
  const unit = UNIT[state.obj], all = ["bfs", "ucs", "astar"].map(a => [a, result(a)]);
  const best = Math.min(...all.filter(([, r]) => r[0]).map(([, r]) => r[1]));
  $("cards").innerHTML = all.map(([a, [path, cost, exp, front]]) => `
    <button class="card ${!state.compare && a === state.alg ? "on" : ""}" data-alg="${a}">
      <span class="dot" style="background:var(--${a})"></span><b>${NAMES[a]}</b>
      <span><span class="cost">${path ? cost.toFixed(1) + " " + unit : "no route"}</span><br>
      <span class="meta" title="largest frontier: ${front}">${path ? path.length - 1 + " roads · " : ""}${exp} places expanded</span></span>
      ${path ? (Math.abs(cost - best) < 1e-6 ? '<span class="badge">optimal</span>' : `<span class="badge warn">+${(cost - best).toFixed(1)} ${unit}</span>`) : ""}
    </button>`).join("");
  document.querySelectorAll(".card").forEach(c => c.onclick = () => { state.alg = c.dataset.alg; state.compare = false; stopAnim(); render(); });

  const path = result(state.alg)[0], st = path ? steps(path) : [];
  $("dir").innerHTML = st.length ? st.map(s => `<li>${P[s.from]} → ${P[s.to]}${s.road ? `<br><span class="m">via ${s.road} · ${Math.round(s.km * 10) / 10} km · ${s.min} min</span>` : ""}</li>`).join("") : "<li>No route.</li>";
  $("total").textContent = st.length ? `Total: ${Math.round(st.reduce((a, s) => a + s.km, 0) * 10) / 10} km, about ${st.reduce((a, s) => a + s.min, 0)} min` : "";

  $("replan").innerHTML = "";
  if (state.traffic !== "none" && state.obj === "time") {
    const usual = DATA.results.none.time[`${state.from}-${state.to}`].ucs[0];
    if (usual) {
      const before = steps(usual, "none").reduce((a, s) => a + s.min, 0), now = steps(usual).reduce((a, s) => a + s.min, 0), opt = result("ucs")[1];
      $("replan").innerHTML = `<div class="note">${now > opt + 1e-6
        ? `The usual route now takes <b>${now} min</b> instead of ${before}. The route on the map saves <b>${Math.round(now - opt)} min</b>.`
        : now > before ? `Traffic adds ${now - before} min, but the usual route is still the fastest (${now} min).` : `This traffic does not touch the usual route (${now} min).`}</div>`;
    }
  }
  history.replaceState(null, "", "#" + new URLSearchParams({from: P[state.from], to: P[state.to], obj: state.obj, traffic: state.traffic}).toString().replace(/\+/g, "%20"));
  draw();
}

let anim = null;
function stopAnim() { if (anim) clearInterval(anim.timer); anim = null; }
$("animate").onclick = () => {
  stopAnim(); state.compare = false; render();
  const order = result(state.alg)[4];
  anim = {k: 0};
  draw();
  anim.timer = setInterval(() => { anim.k++; drawPlaces(); if (anim.k >= order.length) { stopAnim(); draw(); } }, 450);
};
$("compare").onclick = () => { state.compare = !state.compare; stopAnim(); render(); };
$("swap").onclick = () => { [state.from, state.to] = [state.to, state.from]; stopAnim(); render(); };
$("from").onchange = e => { state.from = +e.target.value; stopAnim(); render(); };
$("to").onchange = e => { state.to = +e.target.value; stopAnim(); render(); };
$("traffic").onchange = e => { state.traffic = e.target.value; if (e.target.value !== "none") state.obj = "time"; stopAnim(); render(); };
document.querySelectorAll("#obj button").forEach(b => b.onclick = () => { state.obj = b.dataset.v; stopAnim(); render(); });

render();
fit();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
