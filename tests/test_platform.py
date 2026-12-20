import json, tempfile, unittest
from pathlib import Path
from graph_analytics import Graph, GraphAnalyticsAPI, generators as gen
from graph_analytics import io_formats as io, persistence as per, validation as val
from graph_analytics import visualization as viz, reporting
from graph_analytics.cli import main as cli_main

class TestPlatform(unittest.TestCase):
    def test_edge_list_roundtrip(self):
        g=gen.path_graph(4); h=io.parse_edge_list(io.to_edge_list(g))
        self.assertEqual(h.edge_count(),3)
    def test_csv_roundtrip(self):
        g=gen.star_graph(4); h=io.from_csv(io.to_csv(g)); self.assertEqual(len(h),4)
    def test_adjacency_matrix(self):
        nodes,m=io.adjacency_matrix(gen.path_graph(3))
        self.assertEqual(m[0][1],1.0); self.assertEqual(m[0][2],0.0)
    def test_from_adjacency(self):
        g=io.from_adjacency_matrix([[0,1],[1,0]]); self.assertEqual(g.edge_count(),1)
    def test_json_roundtrip(self):
        g=gen.karate_like(); h=io.from_json(io.to_json(g)); self.assertEqual(len(h),len(g))
    def test_save_load_json(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"g.json"; per.save_json(gen.path_graph(3),p)
            self.assertEqual(len(per.load_json(p)),3)
    def test_graph_store(self):
        with tempfile.TemporaryDirectory() as d:
            store=per.GraphStore(d); store.put("demo",gen.path_graph(4))
            self.assertEqual(store.list(),["demo"]); self.assertEqual(len(store.get("demo")),4)
            store.delete("demo"); self.assertEqual(store.list(),[])
    def test_fingerprint_stable(self):
        self.assertEqual(per.graph_fingerprint(gen.path_graph(3)),per.graph_fingerprint(gen.path_graph(3)))
    def test_validation_negative(self):
        g=Graph(); g.add_edge(1,2,-1)
        codes=[i.code for i in val.validate_graph(g)]; self.assertIn("negative_weight",codes)
        self.assertFalse(val.is_valid(g))
    def test_validation_ok(self):
        self.assertTrue(val.is_valid(gen.path_graph(3)))
    def test_validation_isolated(self):
        g=Graph(); g.add_nodes([1,2]); g.add_edge(1,1)
        codes=[i.code for i in val.validate_graph(g)]; self.assertIn("isolated",codes)
    def test_generators(self):
        self.assertEqual(gen.grid_graph(2,3).edge_count(),7)
        self.assertEqual(gen.complete_bipartite(2,3).edge_count(),6)
        self.assertEqual(len(gen.erdos_renyi(20,0.5,seed=1)),20)
        self.assertEqual(len(gen.barabasi_albert(20,2,seed=1)),20)
        self.assertEqual(gen.watts_strogatz(10,4,0.0,seed=1).edge_count(),20)
    def test_generator_reproducible(self):
        a=gen.erdos_renyi(15,0.4,seed=7); b=gen.erdos_renyi(15,0.4,seed=7)
        self.assertEqual(a.edge_count(),b.edge_count())
    def test_dot(self):
        self.assertIn("graph",viz.to_dot(gen.path_graph(3)))
        self.assertIn("digraph",viz.to_dot(Graph(directed=True)))
    def test_svg(self):
        svg=viz.to_svg(gen.path_graph(3)); self.assertIn("<svg",svg); self.assertIn("<circle",svg)
    def test_ascii_and_histogram(self):
        self.assertIn("Nodes:",viz.ascii_summary(gen.path_graph(3)))
        self.assertIn("#",viz.degree_histogram(gen.star_graph(4)))
    def test_report_markdown(self):
        md=reporting.markdown_report(gen.karate_like()); self.assertIn("# Graph Report",md)
    def test_report_json(self):
        data=json.loads(reporting.json_report(gen.karate_like())); self.assertIn("summary",data)
    def test_api_crud_and_analyze(self):
        api=GraphAnalyticsAPI(); api.create_graph("g"); api.add_edges("g",[(1,2),(2,3),(3,1)])
        self.assertEqual(api.summary("g")["nodes"],3)
        self.assertIn("centrality",api.analyze("g"))
        self.assertEqual(api.shortest_path("g",1,3)["hops"],1)
    def test_api_handle_dispatch(self):
        api=GraphAnalyticsAPI()
        out=api.handle("generate",{"name":"d","kind":"demo"})
        self.assertTrue(out["ok"]); self.assertEqual(out["result"]["nodes"],11)
        out2=api.handle("centrality",{"name":"d","kind":"pagerank"})
        self.assertTrue(out2["result"]["top"])
    def test_api_unknown_graph(self):
        with self.assertRaises(KeyError): GraphAnalyticsAPI().summary("nope")
    def test_cli_demo(self):
        self.assertEqual(cli_main(["demo"]),0)
    def test_cli_generate(self):
        self.assertEqual(cli_main(["generate","path","--n","4"]),0)
    def test_cli_analyze_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"edges.txt"; p.write_text("0 1\n1 2\n")
            self.assertEqual(cli_main(["analyze",str(p),"--format","json"]),0)
            self.assertEqual(cli_main(["shortest",str(p),"0","2"]),0)

if __name__=="__main__": unittest.main()
