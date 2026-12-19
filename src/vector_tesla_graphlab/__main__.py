"""Command line interface."""
import argparse
import json
from dataclasses import asdict
from .core import TOPOLOGIES, analyze, shortest_path, synthetic_graph
from .compare import compare_topologies

def main():
    parser = argparse.ArgumentParser(description="Explore synthetic graph resilience.")
    parser.add_argument("--topology", choices=TOPOLOGIES, default="ring")
    parser.add_argument("--compare", nargs="+", choices=TOPOLOGIES, help="Compare selected topologies")
    parser.add_argument("--nodes", type=int, default=12)
    parser.add_argument("--fail", type=int, nargs="*", default=[])
    parser.add_argument("--source", type=int, default=0)
    parser.add_argument("--target", type=int, default=6)
    args = parser.parse_args()
    try:
        if args.compare:
            comparisons = compare_topologies(args.compare, args.nodes, args.fail, args.source, args.target)
            print(json.dumps({"nodes": args.nodes, "failed": sorted(set(args.fail)),
                              "source": args.source, "target": args.target,
                              "comparisons": [asdict(c) for c in comparisons]},
                             indent=2, allow_nan=False))
            return
        g = synthetic_graph(args.topology, args.nodes)
        path = shortest_path(g, args.source, args.target, args.fail)
        result = asdict(analyze(g, args.fail))
    except ValueError as exc:
        parser.error(str(exc))
    result.update(topology=args.topology, failed=sorted(set(args.fail)),
                  source=args.source, target=args.target, path=path,
                  hops=None if path is None else len(path)-1)
    print(json.dumps(result, indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
