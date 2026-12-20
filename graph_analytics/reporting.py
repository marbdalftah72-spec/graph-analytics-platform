"""Analysis reports (dict / Markdown / JSON)."""
from __future__ import annotations
import json
from .metrics import summary, degree_distribution
from .centrality import degree_centrality, closeness_centrality, betweenness_centrality, pagerank
from .clustering import average_clustering, triangle_count, transitivity
from .community import label_propagation, modularity, community_stats
from .validation import validate_graph
from .algorithms import connected_components, has_cycle, is_tree
from .utils import top_k

def full_analysis(g,top=5,seed=42):
    comms=label_propagation(g,seed=seed) if len(g) else []
    return {
        "summary":summary(g),
        "degree_distribution":{str(k):v for k,v in degree_distribution(g).items()},
        "clustering":{"average":average_clustering(g),"triangles":triangle_count(g),"transitivity":transitivity(g)},
        "centrality":{
            "degree_top":[(str(k),v) for k,v in top_k(degree_centrality(g),top)],
            "closeness_top":[(str(k),v) for k,v in top_k(closeness_centrality(g),top)],
            "betweenness_top":[(str(k),v) for k,v in top_k(betweenness_centrality(g),top)],
            "pagerank_top":[(str(k),v) for k,v in top_k(pagerank(g),top)],
        },
        "communities":{"count":len(comms),"modularity":modularity(g,comms) if comms else 0.0,
                       "stats":[{**s,"members":[str(m) for m in s["members"]]} for s in community_stats(g,comms)]},
        "structure":{"components":len(connected_components(g)),"has_cycle":has_cycle(g),"is_tree":is_tree(g)},
        "validation":[i.to_dict() for i in validate_graph(g)],
    }

def markdown_report(g,top=5):
    a=full_analysis(g,top=top); s=a["summary"]
    lines=[f"# Graph Report: {s['name']}","",
           f"- Directed: {s['directed']}",f"- Nodes: {s['nodes']}",f"- Edges: {s['edges']}",
           f"- Density: {s['density']:.4f}",f"- Average degree: {s['average_degree']:.2f}",
           f"- Components: {s['components']}",f"- Diameter: {s['diameter']}",
           f"- Average path length: {s['average_path_length']:.2f}",
           f"- Average clustering: {a['clustering']['average']:.4f}",
           f"- Triangles: {a['clustering']['triangles']}","",
           "## Top nodes by PageRank",""]
    for name,score in a["centrality"]["pagerank_top"]:
        lines.append(f"- {name}: {score:.4f}")
    lines += ["","## Communities","",
              f"- Count: {a['communities']['count']}",
              f"- Modularity: {a['communities']['modularity']:.4f}","",
              "## Validation",""]
    if a["validation"]:
        for i in a["validation"]:
            lines.append(f"- [{i['level']}] {i['code']}: {i['message']}")
    else:
        lines.append("- No issues.")
    return "\n".join(lines)+"\n"

def json_report(g,top=5):
    return json.dumps(full_analysis(g,top=top),indent=2,default=str)
