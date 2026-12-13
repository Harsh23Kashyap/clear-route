# Clear Route

[Interactive map desk](https://harsh23kashyap.github.io/clear-route/) · [Results](RESULTS.md) · [Frozen protocol](PROTOCOL.md)

A source-bound route-review extension of Paul Blaer and Peter Allen’s view-planning work. The desk uses the author’s released campus map and graph to inspect how point checks and finite clearance affect recorded routes.

**This historic map has unknown physical units. The project does not certify robot safety or reproduce the complete VuePlan system.**

At the primary margin, full-segment point checking returned 255 routes, of which 24 violated the clearance requirement. Clearance checking returned 231 routes with no violations and marked 25 queries unavailable. Shared route lengths were unchanged: the filter rejected inadequate routes rather than finding useful detours at this margin.

## What the desk does

Choose a recorded query, predicate and margin. Inspect the route, compare an unavailable result with the explicitly labelled point control, focus its limiting edge, replay the saved vertex sequence, add browser-local notes and export the exact records. Charts retain the 256-query denominator and show unavailable results separately. No live robot, scanner or route planner runs in the browser.

## Evidence

- All 28 obstacle polygons, 8,710 vertices and 3,764 edges are projected from released author resources, with hashes retained.
- The 256 graph-vertex queries were selected by hashes before geometry scoring.
- Four fixed predicates and three fixed margins produce 3,072 route records.
- Independent rational geometry and separate shortest-path reconstruction validate every edge and result.
- A fresh full execution reproduced 258 complete files byte for byte; 275 scientific files are sealed.

One released edge passes endpoint checks but has an exact interior interval within an obstacle under the fixed polygon interpretation. This is a finding about the released decimals, not a claim about original robot behavior or a general upstream vulnerability. The explanatory witness is labelled separately from the selected route.

## Reproduce

Python 3.12 or later, standard library only:

```sh
python3 analysis/preflight.py
python3 analysis/check_study.py
python3 analysis/run_study.py --out results/fresh
python3 analysis/check_study.py --out results/fresh
python3 verify_release.py
python3 -m http.server 4587 --directory website
```

The runner refuses existing output directories. `INPUT_FREEZE.json` and `EXECUTION_FREEZE.json` record the inputs and code committed before execution; `EVIDENCE_SEAL.json` protects the scientific files. `FORMAT_VALIDATION.md` describes static inspection of the legacy file readers. The Java classes were never executed and are not redistributed.

The first summary omitted the registered retained-edge counts. It remains preserved as `summary.json`; `summary-complete.json` adds them without changing outcomes. The website projects the complete report.

## Boundaries

Configuration-space checking is established geometry, not a new algorithm. These queries share one historic graph; no population confidence claim is made. Off-graph connectors, dynamics, localization error, slope, foliage, scan visibility and physical traversal were not evaluated. The graph was not rebuilt or repaired. See `UI_REVIEW.md` for browser coverage and remaining manual checks.
