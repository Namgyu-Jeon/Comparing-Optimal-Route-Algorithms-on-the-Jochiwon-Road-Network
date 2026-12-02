# Simulation Design

## Explain the Algorithm Before Increasing the Graph

The concept view uses a small graph so each candidate and cost update can be followed. The real-road view then applies the methods to Jochiwon's network. This separates the algorithm's decision process from the additional complexity of a larger graph.

## Make Search States Visible

The display distinguishes the current intersection, previously examined intersections, the road being followed, and the final route. Individual playback allows one method to be examined at a time. Animation speed is controlled separately from calculation time so slower playback does not change the benchmark result.

## Separate Route Quality from Calculation Cost

The experiment reports distance, estimated travel time, and calculation time. With a common normal speed, distance and travel time are proportional. Increased traffic costs break that relationship and can make a longer detour faster.

## Compare Both Reuse Strategies

CCH reuses network preparation across requests. LPA* reuses an earlier search for a related planning problem. Long and short requests, closure, and combined traffic changes expose different costs of these two strategies.

## Control Graph and Route Growth

The fixed-endpoint track expands the available graph while preserving the route request. The growing-route track changes both. The extension summary reports three route-growth conditions so the timing trend can be interpreted alongside the requested route distance.
