# Design decisions and personal contribution

## Start with an explanation the audience can follow

I wanted the audience to understand why a method examines a road, not simply watch colored lines appear. The concept demonstrations therefore belong before the real-road experiments. They let me explain accumulated cost, a remaining-cost estimate, prepared shortcuts, and remembered search state on a graph small enough to follow.

For the real-road views, my requirements focused on distinguishing the current intersection, previously examined intersections, the current road, and the final route. Playback needed to be slow enough to explain while measured calculation time remained separate. Individual algorithm playback also made it easier to discuss one decision at a time.

## Separate route quality from search speed

The two main outcome quantities were travel time and computation time. Distance remained necessary because a longer detour can be faster after congestion. Using the same base speed in the static experiment made the initial model easier to explain, but also meant that distance and travel time were proportional there.

## Add methods with different reuse strategies

CCH and LPA* broadened the original DFS/Dijkstra/A* comparison. CCH introduced preparation that can serve different route requests. LPA* introduced repair of a related search. I wanted these additions to explain the engineering trade-off rather than present A* as an algorithm that had simply become obsolete.

## Use both favorable cases and counterexamples

The long-route CCH result makes the benefit of preparation visible. The short-route result shows its limit. The closure and combined-traffic results do the same for search repair. A result that contradicts an initial expectation is useful when the timer boundaries and workload are clear.

## What I would improve in the experiment design

The growing-route track combines two effects: graph growth and route choice. The fixed-endpoint track helps, but I would make this distinction more prominent from the start. I would also replace the many-request projection with a measured batch that shares one traffic snapshot, and report total preparation and memory costs alongside search times.

The presentation Q&A reinforced a communication lesson: a rounded speedup without its measurement boundary is easy to misinterpret. I now explain cold preparation, changed-cost updates, and prepared route search separately.

## Responsibility

My contribution was the overall project design and non-code work: problem framing, experimental direction, simulation and presentation requirements, result interpretation, the presentation script and materials, and Q&A preparation. Application coding was outside my personal contribution. This portfolio does not assign team implementation work to me individually.
