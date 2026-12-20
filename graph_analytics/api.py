"""API-like facade over the platform (in-process, JSON-friendly)."""
from __future__ import annotations
from .graph import Graph
from . import algorithms, centrality, metrics, community, clustering, generators
from .reporting import full_analysis, markdown_report
from .validation import validate_graph
from .io_formats import parse_edge_list, to_dict, from_dict
from .exceptions import ValidationError

class GraphAnalyticsAPI:
    """Stateful API holding named graphs; every method returns plain data."""
    def __init__(self):
        self._graphs={}
    # CRUD
    def create_graph(self,name,directed=False):
        if name in self._graphs: raise ValidationError(f"graph {name!r} exists")
        self._graphs[name]=Graph(directed=directed,name=name)
        return {"name":name,"directed":directed,"nodes":0,"edges":0}
    def delete_graph(self,name):
        self._get(name); del self._graphs[name]; return {"deleted":name}
    def list_graphs(self):
        return [{"name":n,"directed":g.directed,"nodes":len(g),"edges":g.edge_count()}
                for n,g in sorted(self._graphs.items())]
    def _get(self,name):
        if name not in self._graphs: raise KeyError(f"unknown graph {name!r}")
        return self._graphs[name]
    def get_graph(self,name): return self._get(name)
    def add_node(self,name,node,**attrs):
        g=self._get(name); g.add_node(node,**attrs); return {"node":node,"nodes":len(g)}
    def add_edge(self,name,u,v,weight=1.0):
        g=self._get(name); g.add_edge(u,v,weight)
        return {"source":u,"target":v,"weight":weight,"edges":g.edge_count()}
    def add_edges(self,name,edges):
        g=self._get(name); g.add_edges(edges); return {"edges":g.edge_count(),"nodes":len(g)}
    def remove_node(self,name,node):
        g=self._get(name); g.remove_node(node); return {"nodes":len(g)}
    def remove_edge(self,name,u,v):
        g=self._get(name); g.remove_edge(u,v); return {"edges":g.edge_count()}
    def import_edge_list(self,name,text,directed=False):
        self._graphs[name]=parse_edge_list(text,directed=directed)
        self._graphs[name].name=name
        g=self._graphs[name]; return {"name":name,"nodes":len(g),"edges":g.edge_count()}
    def generate(self,name,kind,**params):
        builders={"path":generators.path_graph,"cycle":generators.cycle_graph,
                  "complete":generators.complete_graph,"star":generators.star_graph,
                  "erdos_renyi":generators.erdos_renyi,"barabasi_albert":generators.barabasi_albert,
                  "random_tree":generators.random_tree,"grid":generators.grid_graph,
                  "demo":lambda:generators.karate_like()}
        if kind not in builders: raise ValidationError(f"unknown generator {kind!r}")
        g=builders[kind](**params); g.name=name; self._graphs[name]=g
        return {"name":name,"kind":kind,"nodes":len(g),"edges":g.edge_count()}
    # queries
    def summary(self,name): return metrics.summary(self._get(name))
    def analyze(self,name,top=5): return full_analysis(self._get(name),top=top)
    def report_markdown(self,name,top=5): return markdown_report(self._get(name),top=top)
    def validate(self,name,**kw):
        return [i.to_dict() for i in validate_graph(self._get(name),**kw)]
    def shortest_path(self,name,start,target,weighted=True):
        g=self._get(name)
        path=algorithms.shortest_path(g,start,target,weighted=weighted)
        length=algorithms.shortest_path_length(g,start,target,weighted=weighted)
        return {"path":path,"length":length,"hops":len(path)-1}
    def centrality(self,name,kind="pagerank",top=10):
        g=self._get(name)
        fns={"degree":centrality.degree_centrality,"closeness":centrality.closeness_centrality,
             "betweenness":centrality.betweenness_centrality,"pagerank":centrality.pagerank,
             "eigenvector":centrality.eigenvector_centrality}
        if kind not in fns: raise ValidationError(f"unknown centrality {kind!r}")
        scores=fns[kind](g)
        ranked=sorted(scores.items(),key=lambda kv:-kv[1])[:top]
        return {"kind":kind,"scores":{str(k):v for k,v in scores.items()},
                "top":[{"node":str(k),"score":v} for k,v in ranked]}
    def communities(self,name,seed=42):
        g=self._get(name); comms=community.label_propagation(g,seed=seed)
        return {"count":len(comms),"modularity":community.modularity(g,comms),
                "communities":[sorted([str(x) for x in c]) for c in comms]}
    def components(self,name):
        g=self._get(name)
        return {"components":[sorted([str(x) for x in c]) for c in algorithms.connected_components(g)]}
    def clustering(self,name):
        g=self._get(name)
        return {"average":clustering.average_clustering(g),"triangles":clustering.triangle_count(g),
                "local":{str(k):v for k,v in clustering.local_clustering(g).items()}}
    def export(self,name): return to_dict(self._get(name))
    def import_dict(self,name,data):
        g=from_dict(data); g.name=name; self._graphs[name]=g
        return {"name":name,"nodes":len(g),"edges":g.edge_count()}
    def handle(self,method,params=None):
        """Dispatch table mimicking an RPC/HTTP handler."""
        params=params or {}
        routes={"create_graph":self.create_graph,"delete_graph":self.delete_graph,
                "list_graphs":lambda: self.list_graphs(),"add_node":self.add_node,
                "add_edge":self.add_edge,"summary":self.summary,"analyze":self.analyze,
                "validate":self.validate,"shortest_path":self.shortest_path,
                "centrality":self.centrality,"communities":self.communities,
                "components":self.components,"clustering":self.clustering,
                "generate":self.generate,"export":self.export}
        if method not in routes: raise ValidationError(f"unknown method {method!r}")
        return {"ok":True,"method":method,"result":routes[method](**params)}
