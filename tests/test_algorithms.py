import unittest
from graph_analytics import Graph, generators as gen
from graph_analytics import algorithms as alg, pathfinding as pf
from graph_analytics.exceptions import NoPathError, CycleError

class TestAlgorithms(unittest.TestCase):
    def test_bfs_order(self):
        self.assertEqual(alg.bfs(gen.path_graph(4),0),[0,1,2,3])
    def test_bfs_levels(self):
        self.assertEqual(alg.bfs_levels(gen.path_graph(4),0)[3],3)
    def test_dfs_visits_all(self):
        self.assertEqual(sorted(alg.dfs(gen.complete_graph(5),0)),list(range(5)))
    def test_components(self):
        g=Graph(); g.add_edges([(1,2),(3,4)])
        self.assertEqual(len(alg.connected_components(g)),2)
    def test_scc(self):
        g=Graph(directed=True); g.add_edges([(1,2),(2,1),(2,3)])
        comps=alg.strongly_connected_components(g)
        self.assertIn({1,2},comps)
    def test_topological(self):
        g=Graph(directed=True); g.add_edges([(1,2),(2,3),(1,3)])
        order=alg.topological_sort(g); self.assertLess(order.index(1),order.index(3))
    def test_topological_cycle(self):
        g=Graph(directed=True); g.add_edges([(1,2),(2,1)])
        with self.assertRaises(CycleError): alg.topological_sort(g)
    def test_has_cycle_undirected(self):
        self.assertTrue(alg.has_cycle(gen.cycle_graph(4)))
        self.assertFalse(alg.has_cycle(gen.path_graph(4)))
    def test_dijkstra(self):
        g=Graph(); g.add_edge(0,1,1); g.add_edge(1,2,1); g.add_edge(0,2,10)
        dist,_=alg.dijkstra(g,0); self.assertEqual(dist[2],2)
    def test_shortest_path_weighted(self):
        g=Graph(); g.add_edge(0,1,1); g.add_edge(1,2,1); g.add_edge(0,2,10)
        self.assertEqual(alg.shortest_path(g,0,2),[0,1,2])
    def test_shortest_path_unweighted(self):
        self.assertEqual(alg.shortest_path(gen.path_graph(5),0,4,weighted=False),[0,1,2,3,4])
    def test_no_path(self):
        g=Graph(); g.add_nodes([1,2])
        with self.assertRaises(NoPathError): alg.shortest_path(g,1,2)
    def test_bellman_negative(self):
        g=Graph(directed=True); g.add_edge(0,1,2); g.add_edge(1,2,-1)
        dist,_=alg.bellman_ford(g,0); self.assertEqual(dist[2],1)
    def test_bellman_negative_cycle(self):
        g=Graph(directed=True); g.add_edge(0,1,1); g.add_edge(1,0,-3)
        with self.assertRaises(CycleError): alg.bellman_ford(g,0)
    def test_floyd(self):
        fw=alg.floyd_warshall(gen.path_graph(4)); self.assertEqual(fw[0][3],3)
    def test_mst(self):
        mst=alg.minimum_spanning_tree(gen.complete_graph(4))
        self.assertEqual(len(mst),3)
    def test_is_tree(self):
        self.assertTrue(alg.is_tree(gen.random_tree(10,seed=1)))
        self.assertFalse(alg.is_tree(gen.cycle_graph(4)))
    def test_astar(self):
        self.assertEqual(pf.astar(gen.path_graph(5),0,4),[0,1,2,3,4])
    def test_bidirectional(self):
        p=pf.bidirectional_bfs(gen.path_graph(6),0,5); self.assertEqual(p[0],0); self.assertEqual(p[-1],5)
    def test_all_simple_paths(self):
        paths=pf.all_simple_paths(gen.complete_graph(4),0,3); self.assertTrue(len(paths)>=3)
    def test_k_shortest(self):
        paths=pf.k_shortest_simple_paths(gen.complete_graph(4),0,3,k=2); self.assertEqual(len(paths),2)

if __name__=="__main__": unittest.main()
