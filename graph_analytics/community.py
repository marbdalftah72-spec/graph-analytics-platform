"""Community detection."""
from __future__ import annotations
import random
from collections import Counter, defaultdict
from .algorithms import connected_components

def label_propagation(g,seed=None,max_iter=100):
    rng=random.Random(seed)
    labels={n:i for i,n in enumerate(g.nodes)}
    ug=g.to_undirected() if g.directed else g
    for _ in range(max_iter):
        order=list(g.nodes); rng.shuffle(order); changed=False
        for n in order:
            neigh=ug.neighbors(n)
            if not neigh: continue
            counts=Counter(labels[v] for v in neigh)
            best=max(counts.values())
            candidates=[lab for lab,c in counts.items() if c==best]
            chosen=min(candidates)
            if labels[n]!=chosen:
                labels[n]=chosen; changed=True
        if not changed: break
    groups=defaultdict(set)
    for n,lab in labels.items(): groups[lab].add(n)
    return sorted(groups.values(),key=len,reverse=True)

def modularity(g,communities):
    ug=g.to_undirected() if g.directed else g
    m=ug.edge_count()
    if m==0: return 0.0
    comm_of={}
    for i,c in enumerate(communities):
        for n in c: comm_of[n]=i
    q=0.0
    for u in ug.nodes:
        for v in ug.nodes:
            if comm_of.get(u)==comm_of.get(v):
                a=1 if ug.has_edge(u,v) else 0
                q+=a-(ug.degree(u)*ug.degree(v))/(2*m)
    return q/(2*m)

def community_stats(g,communities):
    stats=[]
    for i,c in enumerate(communities):
        sub=g.subgraph(c)
        internal=sub.edge_count()
        external=sum(1 for e in g.edges if (e.source in c)!=(e.target in c))
        stats.append({"id":i,"size":len(c),"internal_edges":internal,"external_edges":external,
                      "members":sorted(c,key=str)})
    return stats

def girvan_newman_step(g):
    """Remove highest-betweenness edge (one step); returns removed edge or None."""
    from .centrality import betweenness_centrality
    # Edge betweenness approximation via node betweenness of endpoints
    if g.edge_count()==0: return None
    cb=betweenness_centrality(g)
    e=max(g.edges,key=lambda e:cb.get(e.source,0)+cb.get(e.target,0))
    g.remove_edge(e.source,e.target)
    return (e.source,e.target)
