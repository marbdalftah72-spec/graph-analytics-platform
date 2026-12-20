import unittest
from graph_analytics import Graph
from graph_analytics.exceptions import NodeNotFoundError, EdgeNotFoundError
from graph_analytics import generators as gen

class TestCore(unittest.TestCase):
    def test_add_node_edge(self):
        g=Graph(); g.add_edge("a","b",2.5)
        self.assertEqual(len(g),2); self.assertEqual(g.edge_count(),1); self.assertEqual(g.weight("a","b"),2.5)
    def test_undirected_symmetric(self):
        g=Graph(); g.add_edge(1,2); self.assertTrue(g.has_edge(2,1))
    def test_directed_asymmetric(self):
        g=Graph(directed=True); g.add_edge(1,2)
        self.assertTrue(g.has_edge(1,2)); self.assertFalse(g.has_edge(2,1))
    def test_remove_node(self):
        g=gen.path_graph(4); g.remove_node(1)
        self.assertEqual(len(g),3); self.assertFalse(g.has_edge(0,1))
    def test_remove_missing_node(self):
        with self.assertRaises(NodeNotFoundError): Graph().remove_node("x")
    def test_remove_edge(self):
        g=gen.path_graph(3); g.remove_edge(0,1); self.assertFalse(g.has_edge(0,1)); self.assertFalse(g.has_edge(1,0))
    def test_remove_missing_edge(self):
        with self.assertRaises(EdgeNotFoundError): Graph().remove_edge(1,2)
    def test_degree(self):
        g=gen.star_graph(5); self.assertEqual(g.degree(0),4); self.assertEqual(g.degree(1),1)
    def test_self_loop_degree(self):
        g=Graph(); g.add_edge(1,1); self.assertEqual(g.self_loops(),[1]); self.assertEqual(g.degree(1),2)
    def test_isolated(self):
        g=Graph(); g.add_nodes([1,2,3]); g.add_edge(1,2); self.assertEqual(g.isolated_nodes(),[3])
    def test_copy_independent(self):
        g=gen.path_graph(3); h=g.copy(); h.add_edge(0,2); self.assertFalse(g.has_edge(0,2))
    def test_subgraph(self):
        g=gen.complete_graph(4); s=g.subgraph([0,1,2]); self.assertEqual(s.edge_count(),3)
    def test_reverse(self):
        g=Graph(directed=True); g.add_edge(1,2); r=g.reverse(); self.assertTrue(r.has_edge(2,1))
    def test_node_attrs(self):
        g=Graph(); g.add_node("a",label="A",score=3)
        self.assertEqual(g.node_attrs("a")["label"],"A")
    def test_weighted_degree(self):
        g=Graph(); g.add_edge(1,2,3); g.add_edge(1,3,4); self.assertEqual(g.weighted_degree(1),7)
    def test_in_out_degree(self):
        g=Graph(directed=True); g.add_edges([(1,2),(1,3),(3,1)])
        self.assertEqual(g.out_degree(1),2); self.assertEqual(g.in_degree(1),1)
    def test_repr(self):
        self.assertIn("nodes=3",repr(gen.path_graph(3)))
    def test_contains_len_iter(self):
        g=gen.path_graph(3); self.assertIn(1,g); self.assertEqual(sorted(g),[0,1,2])

if __name__=="__main__": unittest.main()
