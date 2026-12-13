# Clear Route — prospective route-review study

Frozen before geometry scoring. Sources: Blaer and Allen IROS2007/JFR2009, Section5.2.1 of the latter, and the author’s supporting path-planner report. Input selection was committed at a19f2c1 before predicates or route outcomes were calculated. The released campus graph is not the FortJay point cloud, and this is not full VuePlan or Java runtime reproduction.

## Question and fixed input

How much does a finite-clearance requirement change routes on the released campus graph, relative to the released graph itself, endpoint-only point checks and full-segment point checks? The extension is an auditable route-review application using established configuration-space geometry, not a new shortest-path or collision algorithm. Do not assume endpoint failures exist or that a clearance-filtered route always remains available.

Use all28obstaclepolygons,8710vertices and3764undirectededges in inputs/released-graph.json. The256disjointstart/goalpairs are hash-selected from the largest rawgraphcomponent,3606nodes. No coordinate-validity, route-result or margin-based query selection. Static bytecode inspection establishes zero-based vertex indexing and OR membership over blank-delimited obstaclepolygons. Close each polygon's last edge to its first; retain source vertices and edges, including degeneracies. Do not simplify, repair or reinterpret polygons as holes. Report malformed input if encountered rather than silently repairing it.

Coordinates have unknown physical units. Normalize distances and path lengths by the diagonal of the map-point bounding box. Finite-clearance margins are fixed at0.0005,0.001and0.0025of thisdiagonal; they are sensitivity settings, not calibrated robot dimensions or localization error. Source graph edges are not recomputed; endpoints are graph vertices, so off-graph start/goal connectors are outside scope.

## Arms

- released: all finite releasededges, as distributed; no new geometryfilter.
- endpoint: retain onlyedges whose two endpoints are outside closed obstaclepolygons; source-style point-robot interpretation, not an exact execution of legacy floatingpointtests.
- segment: require the entire closed segment to avoid all obstaclepolygons. Exact crossing/contact or interior counts as blocked. Require minimumdistance>1e-10normalizedunits, a declared numericalguard.
- clearance: same fullsegment test, additionally require minimumdistance>margin+1e-10. This is standard circular-body clearance filtering. It provides a geometric statement only under the fixed polygon map, not physical safety certification.

All arms use the same Euclidean edge-length costs and deterministic undirected Dijkstra search (sorted edge/node order, heap ties by vertexID). No radius-dependentcosts, graphrebuilding, shortcuts or parameter tuning. Unreachable queries remain in the denominator and are reported as unavailable, never as zero length or successful avoidance. Zero-length edges are retained if their predicate permits them.

Executiongeometry scales source decimalcoordinates to exact millionth-unit integers for point/segment orientation and winding tests (fileshaveatmost6decimalplaces). Minimumdistance uses ordinaryfloatingpointsegmentprojection normalizedaftercomputation. Store per-edge endpoint flags, crossing flags and minimumclearance. Independentchecker uses a separate parity test, rational parametricsegmentintersections and Fraction point-to-segment squared distances; tolerance1e-9normalizeddistance for savedfloatagreement. Record any edge within1e-9of a margin/guard boundary as ambiguous; exclude such cases from a definitive margin-violation assertion and report counts. Do not move thresholds to remove disagreement.

## Registered endpoints

Primary: count among all256queries of full-segment point-control returned routes that violate margin0.001, paired with the clearance arm’s returned/unavailable counts. Also report clearance violations among available candidate routes, paired availability, and normalized path-length change only on queries returned by both controls. Report exact finitecohort counts, not population confidence claims; allqueries shareonegraph.

Secondary: allthree margins, rawreleasedandendpoint comparisons, countofremovededges, clearancerouteavailability, route-lengthmedian/p95, and affectedqueryIDs. A candidatewithfeweravailablepathsisnotautomaticallybetter. If no violations occur in a control, reportzero. Do not call a mathematical consequence of the clearancefilter a discoverednewalgorithm or an upstreamvulnerability.

## Validation and application

Freeze executionkernel, independentchecker and authored-geometrypreflight beforecohortexecution. Preflightcovers crossing/tangent/collinear/pointsegments/concaveobstacle/interior/exterior and an alternative-route graph. Never usecohortoutcomesforpreflight/tuning. Independentcheckerreconstructs allsourcegeometry predicates, verifies everyedgeclearance, repeatsgraphshortestpaths and audits everyreturnedrouteedge. No endpoint summaries before terminaloutputandindependentpass. Preserve failures andprospectiveamendments. Freshfullrun must match everycomplete resultfile byte-for-byte.

Build ClearRoute: actualcampusmap/graph, methodandmargincontrols, plannedrouteoverlay, inspectablelimitingedge andclearancerecord, routeavailabilitynotice, cohorttradeoffchart, finite playback, browserlocalnotes and exactevidenceexport. Make missingroute/error/loading realstates. Initialcopymustsayfixedhistoricmap/unknownunits/no physicalsafetyclaim. Scientificscope and sourceattribution preserved. No outreach.
