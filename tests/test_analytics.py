import unittest
from graph_analytics import Graph, generators as gen
from graph_analytics import centrality as cen, metrics, clustering as cl, community as com

class TestAnalytics(unittest.TestCase):
    def test_degree_centrality_star(self):
        dc=cen.degree_centrality(gen.star_graph(5)); self.assertEqual(dc[0],1.0)
    def test_closeness_center(self):
        cc=cen.closeness_centrality(gen.path_graph(5)); self.assertGreater(cc[2],cc[0])
    def test_betweenness_path(self):
        bc=cen.betweenness_centrality(gen.path_graph(5)); self.assertGreater(bc[2],bc[0])
    def test_pagerank_sums_one(self):
        pr=cen.pagerank(gen.karate_like()); self.assertAlmostEqual(sum(pr.values()),1.0,places=6)
    def test_pagerank_directed_sink(self):
        g=Graph(directed=True); g.add_edges([(1,2),(2,3)])
        pr=cen.pagerank(g); self.assertGreater(pr[3],pr[1])
    def test_eigenvector(self):
        ev=cen.eigenvector_centrality(gen.star_graph(5)); self.assertGreater(ev[0],ev[1])
    def test_density_complete(self):
        self.assertEqual(metrics.density(gen.complete_graph(4)),1.0)
    def test_density_empty(self):
        g=Graph(); g.add_nodes([1,2,3]); self.assertEqual(metrics.density(g),0.0)
    def test_average_degree(self):
        self.assertEqual(metrics.average_degree(gen.cycle_graph(4)),2.0)
    def test_degree_distribution(self):
        self.assertEqual(metrics.degree_distribution(gen.star_graph(4)),{1:3,3:1})
    def test_diameter(self):
        self.assertEqual(metrics.diameter(gen.path_graph(5)),4)
    def test_average_path_length(self):
        self.assertAlmostEqual(metrics.average_path_length(gen.path_graph(3)),4/3)
    def test_reciprocity(self):
        g=Graph(directed=True); g.add_edges([(1,2),(2,1),(2,3)])
        self.assertAlmostEqual(metrics.reciprocity(g),2/3)
    def test_summary_keys(self):
        s=metrics.summary(gen.karate_like())
        for k in ("nodes","edges","density","diameter"): self.assertIn(k,s)
    def test_clustering_complete(self):
        self.assertEqual(cl.average_clustering(gen.complete_graph(4)),1.0)
    def test_clustering_path(self):
        self.assertEqual(cl.average_clustering(gen.path_graph(4)),0.0)
    def test_triangles(self):
        self.assertEqual(cl.triangle_count(gen.complete_graph(4)),4)
    def test_transitivity(self):
        self.assertEqual(cl.transitivity(gen.complete_graph(4)),1.0)
    def test_core_numbers(self):
        core=cl.core_numbers(gen.complete_graph(4)); self.assertTrue(all(v==3 for v in core.values()))
    def test_label_propagation(self):
        comms=com.label_propagation(gen.karate_like(),seed=42)
        self.assertEqual(sum(len(c) for c in comms),11)
    def test_modularity_range(self):
        g=gen.karate_like(); comms=com.label_propagation(g,seed=1)
        q=com.modularity(g,comms); self.assertGreaterEqual(q,-0.5); self.assertLessEqual(q,1.0)
    def test_community_stats(self):
        g=gen.karate_like(); stats=com.community_stats(g,com.label_propagation(g,seed=1))
        self.assertTrue(all("size" in s for s in stats))

if __name__=="__main__": unittest.main()
