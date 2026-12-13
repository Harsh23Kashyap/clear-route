# View-planning paper notes

Full six-page/373physical-line paper text read, including algorithms1/2, results and references. Visual figure inspection and artifact review pending. No experiment chosen or run. This is a2007paper, not recent work.

Phase1samples candidateviews in known2Dfree space, computesvisibilitypolygons and clips sensor-range, grazing-angle and optionalfield-of-view constraints, then greedycovers wallboundaries. The paper's360degree scanner needs noheadingrestriction. Coverage of2Dfootprints does not certify3Docclusion coverage; the paper explicitly relies onphase2forrepair. Routecost uses collision-free Voronoipaths in aTSPtour, not straightline Euclidean distances.

Phase2initializes unseen/seen-empty/seen-occupied voxels fromactualscans. Occupiedvoxels remain occupied if a raycrosses because voxels may be partiallyfilled. Candidate scannerlocations are groundfree-space voxels. Scores count visible boundary-unseen voxels (adjacentto seen-empty), not allunseenvolume. Raysto frontiercenters are discardedif earlier unseenoroccupiedvoxels occlude orrangefails. Acquireoneview,merge,updatestateandfrontier,recompute. The paper assumesunseenmayoccupiedanddoesnotplace scannerinsideunknownspace. This safetyboundarymustremaininanyextension.

Paper-reported FortJay34scans/2.7millionone-metervoxels/8refinementviews/100frontiervoxelstop; thisprojecthasnotreproducedthem. Outerregions/manuallyplacedscanner andindoorGPS/clutterrestrictions wereexplicit;donotclaimfullautonomouscampusreproduction. Scanruntimeup tohourmakes15–20minuteplanningacceptableinoriginalsetting;modernruntimeclaimsrequireactualmeasurements.

Potentialextensionareasneedprotocoldecisionafterartifactreview: travel-aware nextbestviewtradeoff using reachablepaths andsensorconstraints; uncertainty/audit of stopping when current frontiergainisbelowthreshold; occlusion-awarecachedvisibility exactness. Avoid inventingrealrobotresults. A simulatorwouldbeauthoredgeometry, nottheoriginalFortJaydata. Noavailabilityinferredfromteachingappointmentandnooutreach.

## Expanded journal and supporting artifact intake

The full27-page/1100physical-line JFR2009paper has now been read toEOF, includingallreferences/acknowledgments. IROS2007pages2and4werevisuallyinspected. Journalfigurecaptions/tableswere read, not allfigurepixels. The journal adds grazing-angle handling inPhaseII and a simulatedscanmethod usingOpenGLZbuffer windows. It alreadyreferencescombinedview-and-travelcost planning; merelyaddingtravelcostisnotanewidea. It explicitly proposesvoxel/viewpointgrouping,parallelvisibilityevaluation,aerialsensorsandfoliagehandling. Do not advertise those source-proposed directions as our inventions.

The expanded paperSection5.2.1 repeats the endpoint-based removaldescription for the approximateVoronoigraph. The supportingpath-plannerreport describes both nearestvisible-vertex connection and obstacleboundary concerns. The predicate'sactualimplementationhasnotbeenexecutedorverified; nooriginalvulnerabilityclaim.

The legacyappletHTML exposes map and voronoi resources. Both have been downloaded and hashed. Map has28blank-delimitedblocks;graphhas8710vertexlines/3764edgelines. Edgeformatlooks likeFortunebisector-id/endpoint-index/endpoint-index, butindexconventionandpolygonsemanticsmustbevalidatedbeforeuse. NoJavaapplet/classwasexecuted. Thisisreleasedauthordata, notourgeneratedgraph. It isnot theFortJaypointcloud or voxelmodel and cannotstand in forfullVuePlanreproduction.

Prospectiveextensioncandidate: source-boundrouteclearancereview onthereleasedcampusgraph, comparingendpoint-onlyculling,fullsegmentpointrobotvalidationandfinite-clearancevalidation. Knownconfiguration-spacegeometryisnotanewalgorithm. Needfixedqueries/radiusnormalizationandindependentgeometrychecks;nooutcomesseenorcomputed. No physicalmapunits/robotradius/safetycertificationcanbeinferredfromtheseunitlessfiles.
