# Released-data format validation

Static disassembly only with installed javap26. No applet or author class executed. SHA acquisition records retain original classbytes; no claim of end-to-end legacy execution.

- `Voronoi.readFromURL`: four-token e records load integerfields l,v1,v2; three-token v records append coordinatevertices in readorder.
- `convertToLineSegs`: v1/v2 are passed directly to Vector.elementAt, with no index decrement. Therefore endpoints are zero-based positions, not edgeIDs or one-based indices.
- `Map.readFromURL`: blankline closes a polygon; equal repeatedfirst/lastpoint is removed. Every block enters polygons; pointInPolys ORs membership over polygons, not a nestedholes/evenoddglobalmap interpretation.
- `Voronoi.elimination`: marks vertices outside suppliedbounds or insidepolygon, retains finiteedges only ifbothendpoints unmarked. This is static confirmation of this predicate in downloadedclass, not execution of its numerical behavior or proof that releasededgeswerecreatedbythisexactversion.
- `PathPlanApplet.loadMap(mapURL,voronoiURL)` reads existingresources directly; it doesnot invoke the executable pathPlanCrutchNoSS used by the alternate localfile overload. Neither overload was run here.

Evidence: sources/applet-bytecode.txt, map-bytecode.txt, voronoi-bytecode.txt; relevant methods inspected. Initial fullapplettext output truncated; no exhaustivewholeclassreview claimed. Sourcebytesandmetadata retained. The parsing script documents exact chosenprojection withoutcomputingcollisionorclearanceoutcomes.
