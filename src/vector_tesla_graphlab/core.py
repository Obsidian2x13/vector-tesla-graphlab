"""Undirected, unweighted, simple graphs with integer vertex IDs."""
from collections import deque
from dataclasses import dataclass
from typing import Iterable, Literal

@dataclass(frozen=True)
class Graph:
    """Immutable graph; vertices are integers from 0 to n-1."""
    n: int
    edges: tuple[tuple[int, int], ...]

    def __post_init__(self):
        if type(self.n) is not int or self.n < 1:
            raise ValueError("n must be a positive integer")
        normalized = set()
        for u, v in self.edges:
            self.validate_vertex(u)
            self.validate_vertex(v)
            if u == v:
                raise ValueError("Self-loops are not supported")
            normalized.add(tuple(sorted((u, v))))
        object.__setattr__(self, "edges", tuple(sorted(normalized)))

    def validate_vertex(self, node: int) -> None:
        if type(node) is not int or not 0 <= node < self.n:
            raise ValueError(f"Invalid vertex: {node!r}")

    def adjacency(self, failed: Iterable[int] = ()) -> dict[int, tuple[int, ...]]:
        blocked = set(failed)
        for node in blocked:
            self.validate_vertex(node)
        adjacent = {i: [] for i in range(self.n) if i not in blocked}
        for u, v in self.edges:
            if u in adjacent and v in adjacent:
                adjacent[u].append(v)
                adjacent[v].append(u)
        return {u: tuple(sorted(v)) for u, v in adjacent.items()}

@dataclass(frozen=True)
class Report:
    total_vertices: int
    active_vertices: int
    active_edges: int
    components: int
    largest_component: int
    cycle_rank: int
    reachable_pair_fraction: float | None

def analyze(graph: Graph, failed: Iterable[int] = ()) -> Report:
    """Measure residual connectivity and cycle rank after vertex removal.

    Pair fraction is computed among surviving vertices. It is None if fewer
    than two survive. An empty residual graph has zero components and cycles.
    """
    adj = graph.adjacency(failed)
    seen = set()
    sizes = []
    for root in adj:
        if root in seen:
            continue
        seen.add(root)
        todo = [root]
        size = 0
        while todo:
            u = todo.pop()
            size += 1
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        sizes.append(size)
    n = len(adj)
    m = sum(map(len, adj.values())) // 2
    fraction = (sum(s*(s-1) for s in sizes) / (n*(n-1))) if n >= 2 else None
    return Report(graph.n, n, m, len(sizes), max(sizes, default=0),
                  m-n+len(sizes), fraction)

def shortest_path(graph: Graph, source: int, target: int,
                  failed: Iterable[int] = ()) -> list[int] | None:
    """Return one deterministic minimum-hop route, or None if unreachable."""
    graph.validate_vertex(source)
    graph.validate_vertex(target)
    adj = graph.adjacency(failed)
    if source not in adj or target not in adj:
        return None
    parents = {source: None}
    todo = deque([source])
    while todo:
        u = todo.popleft()
        if u == target:
            path = []
            while u is not None:
                path.append(u)
                u = parents[u]
            return path[::-1]
        for v in adj[u]:
            if v not in parents:
                parents[v] = u
                todo.append(v)
    return None

def synthetic_graph(kind: Literal["path", "ring", "wheel"], n: int = 12) -> Graph:
    """Generate an illustrative graph without private project data.

    The wheel uses vertex 0 as its hub; the remaining vertices form a rim.
    """
    if type(n) is not int or n < 4:
        raise ValueError("Synthetic graphs require n >= 4")
    if kind == "path":
        edges = [(i, i+1) for i in range(n-1)]
    elif kind == "ring":
        edges = [(i, (i+1) % n) for i in range(n)]
    elif kind == "wheel":
        edges = [(i, i+1) for i in range(1, n-1)] + [(n-1, 1)]
        edges += [(0, i) for i in range(1, n)]
    else:
        raise ValueError(f"Unknown topology: {kind!r}")
    return Graph(n, tuple(edges))
