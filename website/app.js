"use strict";
const $ = (s) => document.querySelector(s),
  NS = "http://www.w3.org/2000/svg",
  labels = {
    released: "Released graph",
    endpoint: "Endpoint only",
    segment: "Full-segment point",
    clearance: "Finite clearance",
  };
let study,
  map,
  payload,
  arm = "clearance",
  margin = "0.001",
  cache = new Map(),
  token = 0,
  notes = {},
  timer = null,
  step = 0,
  currentBox = null,
  inspection = null;
const row = () => payload.results[margin][arm],
  key = () => `${payload.query.id}:${margin}:${arm}`,
  fmt = (n) => Number(n).toFixed(6);
try {
  notes = JSON.parse(localStorage.getItem("clear-route-notes") || "{}");
} catch {}
let dark = false;
try {
  dark = localStorage.getItem("clear-route-theme") === "dark";
} catch {}
function theme() {
  document.body.classList.toggle("dark", dark);
  $("#theme").textContent = dark ? "Light" : "Dark";
  $("#theme").setAttribute(
    "aria-label",
    `Switch to ${dark ? "light" : "dark"} theme`,
  );
}
theme();
$("#theme").onclick = () => {
  dark = !dark;
  theme();
  try {
    localStorage.setItem("clear-route-theme", dark ? "dark" : "light");
  } catch {}
};
$("#font").onclick = () => {
  const on = document.body.classList.toggle("large");
  $("#font").textContent = on ? "Standard text" : "Larger text";
  $("#font").setAttribute("aria-pressed", String(on));
};
function stop() {
  clearInterval(timer);
  timer = null;
  $("#play").textContent = "Replay saved path";
}
function fail(text, retry) {
  $("#status").replaceChildren();
  const p = document.createElement("p");
  p.textContent = text;
  const b = document.createElement("button");
  b.textContent = "Retry";
  b.onclick = retry;
  $("#status").append(p, b);
}
async function json(url, gzip = false) {
  const r = await fetch(url, { cache: "no-cache" });
  if (!r.ok) throw Error(`Recorded file returned HTTP ${r.status}`);
  if (!gzip) return r.json();
  const bytes = new Uint8Array(await r.arrayBuffer());
  if (bytes[0] === 31 && bytes[1] === 139) {
    if (!window.DecompressionStream)
      throw Error(
        "This browser cannot decode records; use a current browser or the repository",
      );
    return JSON.parse(
      await new Response(
        new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip")),
      ).text(),
    );
  }
  return JSON.parse(new TextDecoder().decode(bytes));
}
function options(id) {
  const filter = $("#filter").value,
    items = study.queries.filter(
      (q) => filter === "all" || q.status[margin] === filter,
    );
  $("#query").replaceChildren(
    ...items.map(
      (q) =>
        new Option(
          `${q.id} · ${q.status[margin] === "returned" ? "returned" : "unavailable"}`,
          q.id,
        ),
    ),
  );
  if (items.some((q) => q.id === id)) $("#query").value = id;
  return $("#query").value;
}
async function load(id) {
  const mine = ++token;
  stop();
  payload = null;
  $("#case-body").hidden = true;
  $("#status").textContent = "Loading recorded query…";
  try {
    const q = study.queries.find((q) => q.id === id);
    if (!q) throw Error("No queries match this filter");
    let bundle = cache.get(q.bundle);
    if (!bundle) {
      bundle = await json(`data/${q.bundle}.json.gz`, true);
      cache.set(q.bundle, bundle);
    }
    if (mine !== token) return;
    payload = bundle[id];
    $("#status").textContent = "";
    $("#case-body").hidden = false;
    render();
  } catch (e) {
    if (mine !== token) return;
    fail(e.message + ". No route result is shown.", () => load(id));
  }
}
function svg(name, attrs, text) {
  const e = document.createElementNS(NS, name);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text !== undefined) e.textContent = text;
  return e;
}
const xy = (p) => `${p[0]},${-p[1]}`,
  vertices = () => map.graph.vertices;
function linePath(ids) {
  return ids.map((i, j) => (j ? "L" : "M") + xy(vertices()[i])).join(" ");
}
function box(points, padding = 0.08) {
  const xs = points.map((p) => p[0]),
    ys = points.map((p) => -p[1]),
    minx = Math.min(...xs),
    maxx = Math.max(...xs),
    miny = Math.min(...ys),
    maxy = Math.max(...ys),
    size = Math.max(
      maxx - minx,
      maxy - miny,
      (map.geometry.diagonal_integer_units / 1e6) * 0.006,
    );
  const w = Math.max(maxx - minx, size * 0.25),
    h = Math.max(maxy - miny, size * 0.25);
  return [
    minx - padding * size,
    miny - padding * size,
    w + 2 * padding * size,
    h + 2 * padding * size,
  ];
}
function setBox(b) {
  currentBox = b;
  $("#map").setAttribute("viewBox", b.join(" "));
}
function routePoints() {
  return row().status === "returned"
    ? row().vertices.map((i) => vertices()[i])
    : [vertices()[payload.query.start], vertices()[payload.query.goal]];
}
function limiting(r) {
  return r.status === "returned"
    ? r.edge_indices.reduce((a, b) =>
        map.geometry.measurements[a].clearance <=
        map.geometry.measurements[b].clearance
          ? a
          : b,
      )
    : null;
}
function baseDrawing(parent, graph = false) {
  parent.replaceChildren();
  for (const polygon of map.graph.polygons)
    parent.append(
      svg("polygon", {
        points: polygon.map(xy).join(" "),
        fill: "var(--wash)",
        stroke: "var(--muted)",
        "stroke-width": 0.8,
        "vector-effect": "non-scaling-stroke",
      }),
    );
  if (graph) {
    let path = "";
    for (const e of map.graph.edges)
      path += `M${xy(vertices()[e.u])}L${xy(vertices()[e.v])}`;
    parent.append(
      svg("path", {
        d: path,
        fill: "none",
        stroke: "var(--line)",
        "stroke-width": 0.7,
        "vector-effect": "non-scaling-stroke",
      }),
    );
  }
}
function draw() {
  const r = row(),
    g = $("#drawing");
  baseDrawing(g, $("#show-graph").checked);
  const compare =
    r.status !== "returned" && $("#show-control").checked
      ? payload.results[margin].segment
      : null;
  if (compare?.status === "returned")
    g.append(
      svg("path", {
        d: linePath(compare.vertices),
        fill: "none",
        stroke: "var(--muted)",
        "stroke-width": 3,
        "stroke-dasharray": "6 5",
        "vector-effect": "non-scaling-stroke",
      }),
    );
  if (r.status === "returned")
    g.append(
      svg("path", {
        d: linePath(r.vertices),
        fill: "none",
        stroke: r.violates_margin ? "#914b51" : "var(--copper)",
        "stroke-width": 3,
        "vector-effect": "non-scaling-stroke",
      }),
    );
  const radius = (map.geometry.diagonal_integer_units / 1e6) * 0.004;
  for (const [id, name] of [
    [payload.query.start, "Start"],
    [payload.query.goal, "Goal"],
  ]) {
    const p = vertices()[id];
    g.append(
      svg("circle", {
        cx: p[0],
        cy: -p[1],
        r: radius,
        fill: "var(--surface)",
        stroke: "var(--ink)",
        "stroke-width": 2,
        "vector-effect": "non-scaling-stroke",
      }),
    );
    g.append(
      svg(
        "text",
        {
          x: p[0] + radius * 1.6,
          y: -p[1] - radius,
          "font-size": radius * 3.5,
        },
        name,
      ),
    );
  }
  if (inspection !== null) {
    const e = map.graph.edges[inspection];
    g.append(
      svg("path", {
        d: linePath([e.u, e.v]),
        fill: "none",
        stroke: "#914b51",
        "stroke-width": 6,
        "vector-effect": "non-scaling-stroke",
      }),
    );
  }
  if (r.status === "returned") {
    const p = vertices()[r.vertices[Math.min(step, r.vertices.length - 1)]];
    g.append(
      svg("circle", {
        cx: p[0],
        cy: -p[1],
        r: radius * 1.2,
        fill: "var(--ink)",
        id: "playhead",
      }),
    );
  }
  $("#caption").textContent =
    r.status === "returned"
      ? `${labels[arm]} · recorded path; ${inspection !== null ? "highlighted edge " + inspection + "." : ""} Unknown physical units.`
      : compare?.status === "returned"
        ? "No candidate route. Dashed path is the full-segment point control for comparison only."
        : "No route returned for this predicate. Only source and destination markers are shown.";
}
function inset(index) {
  const g = $("#inset-drawing");
  if (index === null) {
    g.replaceChildren(
      svg(
        "text",
        { x: 20, y: 80, "font-size": 18 },
        "No returned route to inspect.",
      ),
    );
    $("#inset").setAttribute("viewBox", "0 0 500 300");
    return;
  }
  baseDrawing(g);
  const e = map.graph.edges[index],
    points = [vertices()[e.u], vertices()[e.v]];
  g.append(
    svg("path", {
      d: linePath([e.u, e.v]),
      fill: "none",
      stroke: "#914b51",
      "stroke-width": 4,
      "vector-effect": "non-scaling-stroke",
    }),
  );
  $("#inset").setAttribute("viewBox", box(points, 0.5).join(" "));
}
function render() {
  stop();
  step = 0;
  inspection = null;
  const r = row(),
    q = payload.query;
  $(`input[name=arm][value="${arm}"]`).checked = true;
  $(`input[name=margin][value="${margin}"]`).checked = true;
  $("#meta").textContent = `${q.id} / ${labels[arm]} / margin ${margin}`;
  $("#case-title").textContent = `Vertex ${q.start} → ${q.goal}`;
  $("#verdict").textContent =
    r.status === "returned"
      ? r.violates_margin
        ? "Route returned, but it violates this finite-clearance margin."
        : "Route returned within the selected margin under the fixed map model."
      : "Unavailable: no route remains for these endpoints under this predicate.";
  $("#clearance").textContent =
    r.status === "returned" ? fmt(r.minimum_clearance) : "Unavailable";
  $("#length").textContent =
    r.status === "returned" ? fmt(r.normalized_length) : "—";
  $("#availability").textContent =
    r.status === "returned"
      ? `${r.edge_indices.length} recorded edges. No physical traversal tested.`
      : "This is not a successful route.";
  $("#show-control").checked = false;
  $("#control-label").hidden = r.status === "returned";
  $("#play").disabled = $("#step").disabled = r.status !== "returned";
  $("#route-view").disabled = r.status !== "returned";
  const index = limiting(r);
  $("#inspect").disabled = index === null;
  $("#edge-info").textContent =
    index === null
      ? "No candidate route exists. You can explicitly enable the point-control comparison above."
      : `Edge ${index}, source label ${map.graph.edges[index].id}. Minimum clearance ${fmt(map.geometry.measurements[index].clearance)} of map diagonal.`;
  inset(index);
  $("#edges-table").replaceChildren(
    ...(r.edge_indices || []).map((i) => {
      const e = map.graph.edges[i],
        m = map.geometry.measurements[i],
        tr = document.createElement("tr");
      for (const text of [
        i,
        `${e.u} → ${e.v}`,
        fmt(m.clearance),
        m.segment_blocked ? "Yes" : "No",
      ]) {
        const td = document.createElement("td");
        td.textContent = text;
        tr.append(td);
      }
      return tr;
    }),
  );
  $("#table-caption").textContent =
    r.status === "returned"
      ? "All edges of this selected recorded route."
      : "No route edges: result unavailable.";
  $("#pair-chart").replaceChildren(
    ...Object.entries(labels).map(([a, name]) => {
      const p = document.createElement("p"),
        x = payload.results[margin][a];
      p.textContent = `${name}: ${x.status === "returned" ? fmt(x.minimum_clearance) + " clearance · " + (x.violates_margin ? "violates margin" : "within margin") : "unavailable"}`;
      return p;
    }),
  );
  const idx = $("#query").selectedIndex,
    count = $("#query").options.length;
  $("#previous").disabled = idx <= 0;
  $("#next-query").disabled = idx >= count - 1;
  $("#export-status").textContent = "";
  const u = new URL(location.href);
  u.searchParams.set("query", q.id);
  u.searchParams.set("arm", arm);
  u.searchParams.set("margin", margin);
  u.searchParams.set("filter", $("#filter").value);
  history.replaceState(null, "", u);
  draw();
  setBox(box(routePoints(), 0.1));
  $("#play-status").textContent = "Saved path replay; not robot telemetry.";
}
$("#filter").onchange = () => load(options($("#query").value));
$("#query").onchange = () => load($("#query").value);
for (const e of document.querySelectorAll("input[name=arm]"))
  e.onchange = () => {
    arm = e.value;
    if (payload) render();
  };
for (const e of document.querySelectorAll("input[name=margin]"))
  e.onchange = () => {
    margin = e.value;
    const id = options($("#query").value);
    if (payload && id === payload.query.id) render();
    else load(id);
  };
for (const [id, offset] of [
  ["previous", -1],
  ["next-query", 1],
])
  $("#" + id).onclick = () => {
    const next = $("#query").selectedIndex + offset;
    $("#query").selectedIndex = next;
    load($("#query").value);
  };
$("#show-graph").onchange = draw;
$("#show-control").onchange = draw;
$("#fit").onclick = () => {
  stop();
  setBox(box(map.graph.polygons.flat(), 0.03));
};
$("#route-view").onclick = () => {
  stop();
  setBox(box(routePoints(), 0.1));
};
for (const [id, factor] of [
  ["zoom-in", 0.6],
  ["zoom-out", 1.6],
])
  $("#" + id).onclick = () => {
    stop();
    const [x, y, w, h] = currentBox;
    setBox([
      x + (w * (1 - factor)) / 2,
      y + (h * (1 - factor)) / 2,
      w * factor,
      h * factor,
    ]);
  };
$("#inspect").onclick = () => {
  stop();
  inspection = limiting(row());
  draw();
  const e = map.graph.edges[inspection];
  setBox(box([vertices()[e.u], vertices()[e.v]], 0.5));
};
$("#witness").onclick = () => {
  if (!payload) return;
  stop();
  inspection = 3752;
  draw();
  const e = map.graph.edges[inspection];
  setBox(box([vertices()[e.u], vertices()[e.v]], 0.5));
  $("#caption").textContent =
    "Source-edge witness 3752, independently found inside polygon 0. This highlight is not the selected route.";
  $("#map").scrollIntoView({ block: "center" });
};
function advance() {
  const r = row();
  step = Math.min(
    r.vertices.length - 1,
    step + Math.max(1, Math.ceil((r.vertices.length - 1) / 20)),
  );
  draw();
  $("#play-status").textContent =
    `Saved path vertex ${step + 1} / ${r.vertices.length}`;
  if (step === r.vertices.length - 1) stop();
}
$("#step").onclick = () => {
  stop();
  if (step === row().vertices.length - 1) step = 0;
  advance();
};
$("#play").onclick = (e) => {
  if (timer) {
    stop();
    return;
  }
  if (
    e.detail === 0 ||
    matchMedia("(prefers-reduced-motion: reduce)").matches
  ) {
    advance();
    return;
  }
  step = 0;
  draw();
  $("#play").textContent = "Pause replay";
  timer = setInterval(advance, 140);
};
document.addEventListener("visibilitychange", () => {
  if (document.hidden) stop();
});
new IntersectionObserver((es) => {
  if (!es[0].isIntersecting) stop();
}).observe($("#map"));
matchMedia("(prefers-reduced-motion: reduce)").addEventListener("change", stop);
$("#notes").onclick = () => {
  $("#note-key").textContent = key();
  $("#note-text").value = notes[key()] || "";
  $("#note-dialog").showModal();
};
$("#save").onclick = () => {
  notes[key()] = $("#note-text").value;
  try {
    localStorage.setItem("clear-route-notes", JSON.stringify(notes));
  } catch {
    $("#export-status").textContent =
      "Storage unavailable; notes kept for this visit only.";
  }
};
$("#export").onclick = () => {
  const data = {
    project: "Clear Route",
    scope: study.scope,
    source_revision: study.source_revision,
    query: payload.query,
    arm,
    margin,
    recorded_results: payload.results[margin],
    graph: map.graph,
    geometry: map.geometry,
    notes: notes[key()] || "",
    inspected_edge: inspection,
  };
  const u = URL.createObjectURL(
    new Blob([JSON.stringify(data, null, 2) + "\n"], {
      type: "application/json",
    }),
  );
  const a = document.createElement("a");
  a.href = u;
  a.download = `clear-route-${payload.query.id}-${arm}-${margin}.json`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(u), 1000);
  $("#export-status").textContent =
    "Export requested. Check browser downloads.";
};
function cohort() {
  const parent = $("#cohort-chart");
  for (const m of ["0.0005", "0.001", "0.0025"])
    for (const a of ["segment", "clearance"]) {
      const r = study.summary.conditions[m].arms[a],
        safe = r.returned - r.violating_margin,
        div = document.createElement("div");
      div.className = "stack-row";
      const text = document.createElement("div");
      text.className = "stack-label";
      const name = document.createElement("strong");
      name.textContent = `${m} · ${labels[a]}`;
      const counts = document.createElement("span");
      counts.textContent = `${safe} within / ${r.violating_margin} violating / ${r.unavailable} unavailable`;
      text.append(name, counts);
      const bar = document.createElement("div");
      bar.className = "stack";
      bar.setAttribute("aria-hidden", "true");
      for (const [n, cls] of [
        [safe, "safe"],
        [r.violating_margin, "bad"],
        [r.unavailable, "missing"],
      ]) {
        const s = document.createElement("span");
        s.className = cls;
        s.style.width = `${(100 * n) / 256}%`;
        bar.append(s);
      }
      div.append(text, bar);
      parent.append(div);
    }
  const table = document.createElement("table");
  table.innerHTML =
    '<caption>Complete route counts; denominator 256 each</caption><thead><tr><th scope="col">Margin</th><th scope="col">Predicate</th><th scope="col">Returned</th><th scope="col">Violating</th><th scope="col">Unavailable</th></tr></thead>';
  const body = document.createElement("tbody");
  for (const [m, c] of Object.entries(study.summary.conditions))
    for (const [a, r] of Object.entries(c.arms)) {
      const tr = document.createElement("tr");
      for (const text of [
        m,
        labels[a],
        r.returned,
        r.violating_margin,
        r.unavailable,
      ]) {
        const td = document.createElement("td");
        td.textContent = text;
        tr.append(td);
      }
      body.append(tr);
    }
  table.append(body);
  $("#totals").replaceChildren(table);
}
async function init() {
  try {
    study = await json("study.json");
    map = await json("data/map.json.gz", true);
    const u = new URL(location.href);
    arm = Object.hasOwn(labels, u.searchParams.get("arm"))
      ? u.searchParams.get("arm")
      : "clearance";
    margin = ["0.0005", "0.001", "0.0025"].includes(
      u.searchParams.get("margin"),
    )
      ? u.searchParams.get("margin")
      : "0.001";
    $("#filter").value = ["all", "returned", "unavailable"].includes(
      u.searchParams.get("filter"),
    )
      ? u.searchParams.get("filter")
      : "all";
    $("#app").hidden = false;
    if (!$("#cohort-chart").children.length) cohort();
    await load(options(u.searchParams.get("query")));
  } catch (e) {
    fail(e.message + ". Study or map unavailable.", init);
  }
}
init();
