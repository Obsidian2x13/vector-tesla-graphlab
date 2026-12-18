import unittest
from vector_tesla_graphlab import Graph, analyze, shortest_path, synthetic_graph

class GraphTests(unittest.TestCase):
    def test_baselines(self):
        for kind, cycles in [("path", 0), ("ring", 1), ("wheel", 11)]:
            graph = synthetic_graph(kind, 12)
            r = analyze(graph)
            self.assertEqual((r.components, r.largest_component, r.cycle_rank), (1, 12, cycles))
            self.assertEqual(r.reachable_pair_fraction, 1)

    def test_failure_separates_path(self):
        g = synthetic_graph("path")
        r = analyze(g, [5])
        self.assertEqual((r.active_vertices, r.active_edges, r.components, r.largest_component, r.cycle_rank),
                         (11, 9, 2, 6, 0))
        self.assertAlmostEqual(r.reachable_pair_fraction, 5/11)
        self.assertIsNone(shortest_path(g, 0, 6, [5]))

    def test_ring_reroute(self):
        g = synthetic_graph("ring")
        self.assertEqual(shortest_path(g, 0, 6), list(range(7)))
        self.assertEqual(shortest_path(g, 0, 6, [5]), [0,11,10,9,8,7,6])
        self.assertEqual(analyze(g, [5]).cycle_rank, 0)

    def test_wheel_hub_failure(self):
        g = synthetic_graph("wheel")
        r = analyze(g, [0])
        self.assertEqual((r.components, r.cycle_rank, r.active_vertices), (1,1,11))
        self.assertIsNone(shortest_path(g, 0, 6, [0]))

    def test_empty_and_single(self):
        g = synthetic_graph("ring", 4)
        r = analyze(g, range(4))
        self.assertEqual((r.components, r.cycle_rank, r.largest_component), (0,0,0))
        self.assertIsNone(r.reachable_pair_fraction)
        self.assertIsNone(analyze(g, [1,2,3]).reachable_pair_fraction)
        self.assertEqual(shortest_path(g, 0, 0, [1,2,3]), [0])

    def test_normalization_and_validation(self):
        self.assertEqual(Graph(3, ((1,0),(0,1))).edges, ((0,1),))
        for edges in [((0,0),), ((0,3),), ((True,1),)]:
            with self.assertRaises(ValueError):
                Graph(3, edges)
        with self.assertRaises(ValueError):
            analyze(Graph(3, ()), [3])
        with self.assertRaises(ValueError):
            synthetic_graph("unknown")

    def test_all_failure_subsets(self):
        for kind in ("path","ring","wheel"):
            g = synthetic_graph(kind, 6)
            for mask in range(64):
                failed = [i for i in range(6) if mask & (1 << i)]
                r = analyze(g, failed)
                reachable = 0
                pairs = 0
                active = [i for i in range(6) if i not in failed]
                for i,u in enumerate(active):
                    for v in active[i+1:]:
                        pairs += 1
                        route = shortest_path(g, u, v, failed)
                        if route is not None:
                            reachable += 1
                            self.assertEqual((route[0], route[-1]), (u,v))
                            self.assertTrue(all(x in active for x in route))
                            self.assertTrue(all(tuple(sorted(edge)) in g.edges for edge in zip(route, route[1:])))
                self.assertEqual(r.reachable_pair_fraction, reachable/pairs if pairs else None)
                self.assertGreaterEqual(r.cycle_rank, 0)

if __name__ == "__main__":
    unittest.main()
