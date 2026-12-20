"""Graph generators."""
from __future__ import annotations
import random
from .graph import Graph

def path_graph(n):
    g=Graph(name=f"path-{n}"); g.add_nodes(range(n))
    for i in range(n-1): g.add_edge(i,i+1)
    return g
def cycle_graph(n):
    g=path_graph(n); g.name=f"cycle-{n}"
    if n>2: g.add_edge(n-1,0)
    return g
def complete_graph(n):
    g=Graph(name=f"complete-{n}"); g.add_nodes(range(n))
    for i in range(n):
        for j in range(i+1,n): g.add_edge(i,j)
    return g
def star_graph(n):
    g=Graph(name=f"star-{n}"); g.add_nodes(range(n))
    for i in range(1,n): g.add_edge(0,i)
    return g
def grid_graph(rows,cols):
    g=Graph(name=f"grid-{rows}x{cols}")
    for r in range(rows):
        for c in range(cols):
            g.add_node((r,c))
            if r+1<rows: g.add_edge((r,c),(r+1,c))
            if c+1<cols: g.add_edge((r,c),(r,c+1))
    return g
def complete_bipartite(a,b):
    g=Graph(name=f"K{a},{b}")
    left=[f"L{i}" for i in range(a)]; right=[f"R{i}" for i in range(b)]
    g.add_nodes(left+right)
    for u in left:
        for v in right: g.add_edge(u,v)
    return g
def erdos_renyi(n,p,seed=None,directed=False):
    if not 0<=p<=1: raise ValueError("p must be in [0,1]")
    rng=random.Random(seed); g=Graph(directed=directed,name=f"ER-{n}-{p}")
    g.add_nodes(range(n))
    for i in range(n):
        js=range(n) if directed else range(i+1,n)
        for j in js:
            if i!=j and rng.random()<p: g.add_edge(i,j)
    return g
def barabasi_albert(n,m=2,seed=None):
    if m<1 or n<=m: raise ValueError("require n>m>=1")
    rng=random.Random(seed); g=complete_graph(m+1); g.name=f"BA-{n}-{m}"
    repeated=[]
    for node in g.nodes: repeated.extend([node]*g.degree(node))
    for new in range(m+1,n):
        targets=set()
        while len(targets)<m:
            targets.add(rng.choice(repeated))
        g.add_node(new)
        for t in targets: g.add_edge(new,t)
        repeated.extend([new]*m); repeated.extend(targets)
    return g
def random_tree(n,seed=None):
    rng=random.Random(seed); g=Graph(name=f"tree-{n}"); g.add_nodes(range(n))
    for i in range(1,n): g.add_edge(i,rng.randrange(i))
    return g
def watts_strogatz(n,k=4,p=0.1,seed=None):
    if k%2 or k>=n: raise ValueError("k must be even and < n")
    rng=random.Random(seed); g=Graph(name=f"WS-{n}"); g.add_nodes(range(n))
    for i in range(n):
        for j in range(1,k//2+1):
            g.add_edge(i,(i+j)%n)
    edges=list(g.edges)
    for e in edges:
        if rng.random()<p:
            choices=[x for x in range(n) if x!=e.source and not g.has_edge(e.source,x)]
            if choices:
                g.remove_edge(e.source,e.target); g.add_edge(e.source,rng.choice(choices))
    return g
def karate_like():
    """Small two-community demo graph (synthetic, not the original dataset)."""
    g=Graph(name="two-community-demo")
    g.add_edges([(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,3),(3,6),(6,7),(7,8),(8,6),(8,9),(9,10),(10,8)])
    return g
