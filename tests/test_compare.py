import unittest
from vector_tesla_graphlab import TOPOLOGIES, analyze, compare_topologies, synthetic_graph

class ComparisonTests(unittest.TestCase):
    def test_baselines(self):
        for kind in TOPOLOGIES:
            for n in (4,5,8,12,16,24,32):
                g = synthetic_graph(kind,n)
                self.assertEqual(analyze(g).components,1)
                self.assertEqual(g,synthetic_graph(kind,n))
                self.assertEqual(len(g.edges),len(set(g.edges)))
                self.assertTrue(all(u<v for u,v in g.edges))
    def test_edge_cost(self):
        sizes = {"path":11,"ring":12,"wheel":22,"star":11,"tree":11,"mesh":17,"small-world":18}
        for kind,m in sizes.items():
            self.assertEqual(len(synthetic_graph(kind,12).edges),m)
    def test_shared_failure(self):
        ring,star=compare_topologies(["ring","star"],12,[0],1,6)
        self.assertEqual((ring.components,star.components),(1,11))
        self.assertEqual((ring.initial_edges,star.initial_edges),(12,11))
        self.assertAlmostEqual(ring.reachable_pair_fraction,1)
        self.assertAlmostEqual(ring.original_pair_retention,5/6)
        self.assertEqual(star.original_pair_retention,0)
        self.assertIsNone(star.path)
    def test_all_failed(self):
        for r in compare_topologies(TOPOLOGIES,6,range(6),0,3):
            self.assertIsNone(r.reachable_pair_fraction)
            self.assertEqual(r.original_pair_retention,0)
            self.assertIsNone(r.path)
    def test_original_pair_denominator(self):
        for n in (4,6,12):
            for r in compare_topologies(TOPOLOGIES,n,[],0,n-1):
                self.assertEqual(r.original_pair_retention,1)
        a,b=compare_topologies(["path","ring"],6,[2],0,5)
        self.assertAlmostEqual(a.original_pair_retention,4/15)
        self.assertAlmostEqual(b.original_pair_retention,10/15)
    def test_generator_failures_shared(self):
        a,b=compare_topologies(["ring","star"],12,iter([0]),1,6)
        self.assertEqual(a.active_vertices,b.active_vertices)
        self.assertEqual(a.active_vertices,11)
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            compare_topologies(["ring"],6,[6],0,3)
