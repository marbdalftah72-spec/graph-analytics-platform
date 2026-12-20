"""Import/export formats: edge list, CSV, adjacency matrix, GraphML-like JSON."""
from __future__ import annotations
import csv, io, json
from .graph import Graph

def _coerce(token):
    token=token.strip()
    try: return int(token)
    except ValueError: pass
    try:
        f=float(token)
        return int(f) if f.is_integer() and '.' not in token else f
    except ValueError:
        return token

def parse_edge_list(text,directed=False):
    g=Graph(directed=directed)
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith('#'): continue
        parts=line.replace(',',' ').split()
        if len(parts)==2:
            g.add_edge(_coerce(parts[0]),_coerce(parts[1]))
        elif len(parts)>=3:
            g.add_edge(_coerce(parts[0]),_coerce(parts[1]),float(parts[2]))
        else:
            raise ValueError(f"bad line: {line!r}")
    return g

def to_edge_list(g):
    lines=[f"# {g.name} directed={g.directed}"]
    for e in g.edges:
        lines.append(f"{e.source} {e.target} {e.weight}")
    return "\n".join(lines)+"\n"

def to_csv(g):
    buf=io.StringIO(); w=csv.writer(buf); w.writerow(["source","target","weight"])
    for e in g.edges: w.writerow([e.source,e.target,e.weight])
    return buf.getvalue()

def from_csv(text,directed=False):
    g=Graph(directed=directed)
    reader=csv.DictReader(io.StringIO(text))
    for row in reader:
        w=float(row.get("weight") or 1.0)
        g.add_edge(_coerce(row["source"]),_coerce(row["target"]),w)
    return g

def adjacency_matrix(g):
    nodes=g.nodes; idx={n:i for i,n in enumerate(nodes)}
    m=[[0.0]*len(nodes) for _ in nodes]
    for e in g.edges:
        m[idx[e.source]][idx[e.target]]=e.weight
        if not g.directed: m[idx[e.target]][idx[e.source]]=e.weight
    return nodes,m

def from_adjacency_matrix(matrix,nodes=None,directed=False):
    n=len(matrix); nodes=nodes or list(range(n))
    g=Graph(directed=directed); g.add_nodes(nodes)
    for i in range(n):
        js=range(n) if directed else range(i,n)
        for j in js:
            if matrix[i][j]:
                g.add_edge(nodes[i],nodes[j],float(matrix[i][j]))
    return g

def to_dict(g):
    return {"name":g.name,"directed":g.directed,
            "nodes":[{"id":n,"attrs":{k:str(v) for k,v in g.node_attrs(n).items()}} for n in g.nodes],
            "edges":[{"source":e.source,"target":e.target,"weight":e.weight} for e in g.edges]}

def from_dict(data):
    g=Graph(directed=data.get("directed",False),name=data.get("name","graph"))
    for nd in data.get("nodes",[]):
        if isinstance(nd,dict): g.add_node(nd["id"],**nd.get("attrs",{}))
        else: g.add_node(nd)
    for e in data.get("edges",[]):
        g.add_edge(e["source"],e["target"],e.get("weight",1.0))
    return g

def to_json(g,indent=2):
    return json.dumps(to_dict(g),indent=indent,default=str)

def from_json(text):
    return from_dict(json.loads(text))
