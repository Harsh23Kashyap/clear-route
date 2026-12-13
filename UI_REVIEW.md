# Native application review

2026-12-13. Local in-app browser; complete data validation is separate from selected interaction coverage.

## Observed checks

- All 256 query selections rendered with matching query IDs.
- Four representative queries exercised across all four predicates and three margins: 48 views.
- Unavailable filters returned exactly 17, 25 and 84 options. Candidate playback disabled for unavailable routes. Explicit comparison toggle labelled the dashed point-control route separately.
- Map fit, route fit, zoom in/out, graph toggle, limiting-edge focus and exact source-edge witness exercised. Witness caption explicitly distinguishes it from the selected query route.
- Playback start/pause and keyboard next-step worked. Timers are finite and source includes offscreen, visibility and reduced-motion handling; OS motion emulation was not tested.
- Notes Save/reopen/Cancel/Escape worked. Actual exported JSON matched query, entire graph, geometry, all four selected-margin results, saved note and inspected witness ID.
- 320/390/800 CSS-pixel widths matched document width without page overflow. Phone map and notes dialog visually inspected; 390px body text at 19.2px reflowed. This is not true 200% browser zoom.
- Actual query-bundle HTTP404 showed Retry with no result. Restoring the file and Retry loaded the saved route.
- Loaded light/dark axe4.10: zero automatic violations, 41 passes, six manual contrast nodes. Clean browser warning/error logs were empty in the exercised run.
- All 21 runtime files, 256 full query projections, 3,072 route records and 3,764 geometry records match saved science. All 275 scientific seals unchanged.

## Defect fixed

Initial zoomed SVG geometry overflowed its viewport and covered controls. Explicit clipping on map and inset fixed it; the repaired desktop and phone views were inspected. No scientific geometry or result changed.

## Gaps

No spoken screen-reader session, OS reduced-motion emulation, full SVG contrast certification, true zoom, cross-browser matrix or user study. All 3,072 data records were checked; not every record was individually interacted with natively. No physical robot or full original-system reproduction claim.
