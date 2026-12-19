"""Controlled comparisons using the same node count and failed vertex IDs."""
from dataclasses import dataclass
from typing import Iterable
from .core import analyze, shortest_path, synthetic_graph

@dataclass(frozen=True)
class Comparison:
    topology: str
    initial_edges: int
    active_vertices: int
    active_edges: int
    components: int
    largest_component: int
    cycle_rank: int
    reachable_pair_fraction: float | None
    original_pair_retention: float
    path: tuple[int, ...] | None
    hops: int | None

def compare_topologies(kinds: Iterable[str], n: int = 12,
                       failed: Iterable[int] = (), source: int = 0,
                       target: int = 6) -> tuple[Comparison, ...]:
    """Compare equal-sized synthetic graphs with shared vertex failures.

    Initial edges are reported, not equalized. Original-pair retention divides
    surviving reachable pairs by all original unordered pairs. Vertex IDs have
    topology-dependent roles, so matching IDs does not imply matching degree.
    """
    blocked = tuple(failed)
    results = []
    for kind in kinds:
        graph = synthetic_graph(kind, n)
        report = analyze(graph, blocked)
        path = shortest_path(graph, source, target, blocked)
        survivors = report.active_vertices
        retention = (report.reachable_pair_fraction or 0.0) * (
            survivors*(survivors-1)/(n*(n-1)))
        results.append(Comparison(
            kind, len(graph.edges), survivors, report.active_edges,
            report.components, report.largest_component, report.cycle_rank,
            report.reachable_pair_fraction, retention,
            None if path is None else tuple(path),
            None if path is None else len(path)-1))
    return tuple(results)
