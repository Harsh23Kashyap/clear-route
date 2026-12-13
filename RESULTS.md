# Clear Route results

This is a finite, source-bound route-review study on the author’s released campus map and graph. It extends a component of the published view-planning pipeline. It is not a full VuePlan reproduction, execution of the legacy Java applet, or a physical robot safety test.

All256queries were hash-selected before geometry scoring. The frozen graph has28obstaclepolygons,8710vertices and3764edges. Margins are fractions of the map bounding-box diagonal; the physical coordinate units are unknown.

| Margin | Released routes / violations | Endpoint routes / violations | Segment-point routes / violations | Clearance routes / violations |
|---|---:|---:|---:|---:|
| 0.0005 | 256 / 17 | 256 / 17 | 255 / 16 | 239 / 0 |
| 0.001 — primary | 256 / 25 | 256 / 25 | 255 / 24 | 231 / 0 |
| 0.0025 | 256 / 132 | 256 / 132 | 255 / 131 | 172 / 0 |

Violations are among returned routes; unavailable queries remain in the total256denominator. They are not successful routes. No returned route was within1e-9normalizedunits of the margin, so there were no ambiguous route-margin classifications.

**Primary finding:** atmargin0.001, the full-segment point control returns255routes;24violate the finite-clearance requirement. Clearance filtering returns231routes, none violating the requirement, and25queries unavailable. On the231queries both methods return, normalized route lengths are identical. Thus the primary benefit is rejecting inadequate routes, not finding useful detours. This availability cost must remain visible.

At the largest margin, clearance filtering returns172routes and makes84queries unavailable. Among queries shared with the segment control, mean normalized length increases by0.03760608. This is a fixed one-graph sensitivity analysis, not evidence that this margin matches any real robot.

## An exact source-graph witness

All3764releasededges pass our closed-obstacle endpoint test. Full-segment testing rejects one edge: index3752, source label12104, vertices8038and7928. Independent rational intersection reconstruction finds an interior interval within polygon0, bounded by parameters3649262716051/449119891765815and2232422/6959961. This is an exact statement about the released decimals under the study’s polygon interpretation. It does not establish behavior of the original robot, numerical Java predicate, or a general upstream vulnerability. The explanatory witness is posthoc and does not alter the registered cohort.

## Validation

The protocol and both implementations were committed atf21af6a before geometry scoring. Independent parity, rational parametric intersection, Fraction squared distance and separately implemented graph search verified all3764edge measurements and3072route records. A full fresh execution reproduced258complete files byte-for-byte. All275scientificfiles are sealed. No parameter tuning or favorable query selection followed scoring.

The first derived summary omitted the registered retained-edge counts. It remains preserved as summary.json; summary-complete.json adds those counts without changing outcomes or endpoints. At the three margins, clearance retains3611,3508and3108edges respectively, versus3763for the full-segment point control. Endpoint filtering retainsall3764.

## Limits

Configuration-space clearance is established geometry, not a new algorithm. Allqueries share one historic graph; no population confidence interval is claimed. Start/goal connectors off the graph, robot dynamics, localization error, slope, foliage, scanner performance, 3Dvisibility, registration and physical traversal are not simulated. The graph is not recomputed or repaired. This tool supports reviewing saved geometric evidence rather than autonomous navigation or safety certification.
