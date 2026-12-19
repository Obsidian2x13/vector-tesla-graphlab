# Vector Tesla GraphLab

A small, dependency-free Python library for reproducible experiments with graph connectivity, vertex failures and rerouting.

Vector Tesla Open Science · v0.2.0

## Install

Requires Python 3.10 or later. From the repository directory:

```sh
python -m pip install .
```

## Experiment

```python
from vector_tesla_graphlab import synthetic_graph, analyze, shortest_path

graph = synthetic_graph("ring", n=12)
print(analyze(graph, failed=[5]))
print(shortest_path(graph, 0, 6, failed=[5]))
# [0, 11, 10, 9, 8, 7, 6]
```

Or use the CLI:

```sh
python -m vector_tesla_graphlab --topology wheel --nodes 12 --fail 0 --source 1 --target 7
```

## What is measured?

- Connected components and largest surviving component.
- Cycle rank: E − V + C, in the residual undirected graph.
- Reachable-pair fraction: fraction of unordered pairs of surviving vertices in the same component. Undefined (JSON null) if fewer than two survive.
- Deterministic minimum-hop routing using breadth-first search.

Seven synthetic topologies are included: path, ring, wheel, star, binary tree, rectangular grid mesh, and a small-world-inspired shortcut ring. Use `Graph(n, edges)` for custom undirected simple graphs with integer vertices 0 through n−1. Vertex failure removes that vertex and its incident edges. No edge weights, physical propagation, traffic model, hardware measurements, or AI inference are implemented.

## Topology comparison

Compare equal-sized synthetic graphs with the same failed vertex IDs:

```python
from vector_tesla_graphlab import compare_topologies

for result in compare_topologies(["ring", "star"], n=12, failed=[0],
                                 source=1, target=6):
    print(result)
```

```sh
python -m vector_tesla_graphlab --compare ring star --nodes 12 --fail 0 --source 1 --target 6
```

Initial edge counts are reported, not equalized. Equal vertex IDs do not necessarily correspond to equal degree. Both the surviving-pair reachability and original-pair retention are reported. The latter divides the number of reachable surviving pairs by the number of original unordered vertex pairs, so failed vertices count as lost pairs. Unreachable paths are null.

The mesh is a row-major rectangular grid with a possibly partial last row. The shortcut ring adds floor(n/2) non-ring edges (or all available candidates if fewer), deterministically sampled with a fixed seed of 88; it is small-world-inspired, not evidence of small-world properties. This is a fixed synthetic instance, not a random ensemble.

## Browser demo

Open `docs/index.html` through a local static server:

```sh
python -m http.server 8000 --directory docs
```

Then visit http://localhost:8000. Select **Compare two topologies** for the side-by-side comparison and JSON export. The browser uses a separate JavaScript implementation of the same definitions, tested against reference cases and Python-generated fixtures. It does not execute Python or send data to a backend.

## Verification

```sh
python -m unittest discover -s tests -v
node docs/test-demo.mjs
node docs/test-compare.mjs
```

This is a new educational implementation using public mathematical definitions and synthetic data, not a release of the private WK88 geometry, source archives or neural models. Results describe graph connectivity only; they do not establish physical, quantum or electromagnetic behavior.

## License

MIT. Author: Vector Tesla.
