# Vector Tesla GraphLab

A small, dependency-free Python library for reproducible experiments with graph connectivity, vertex failures and rerouting.

Vector Tesla Open Science · v0.1.0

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

Three synthetic topologies are included: path, ring and wheel. Use `Graph(n, edges)` for custom undirected simple graphs with integer vertices 0 through n−1. Vertex failure removes that vertex and its incident edges. No edge weights, physical propagation, traffic model, hardware measurements, or AI inference are implemented.

## Browser demo

Open `docs/index.html` through a local static server:

```sh
python -m http.server 8000 --directory docs
```

Then visit http://localhost:8000. The browser uses a separate JavaScript implementation of the same definitions, tested against reference cases and Python-generated fixtures. It does not execute Python or send data to a backend.

## Verification

```sh
python -m unittest discover -s tests -v
node docs/test-demo.mjs
```

This is a new educational implementation using public mathematical definitions and synthetic data, not a release of the private WK88 geometry, source archives or neural models. Results describe graph connectivity only; they do not establish physical, quantum or electromagnetic behavior.

## License

MIT. Author: Vector Tesla.
