"""Traversal and shortest-path algorithms."""
from __future__ import annotations
import heapq
from collections import deque, defaultdict
from .exceptions import NodeNotFoundError, NoPathError, CycleError

def _check(g,n):
    if n not in g: raise NodeNotFoundError(n)

def bfs(g,start):
    _check(g,start); seen={start}; order=[]; q=deque([start])
    while q:
        u=q.popleft(); order.append(u)
        for v in g.neighbors(u):
            if v not in seen:
                seen.add(v); q.append(v)
    return order

def bfs_levels(g,start):
    _check(g,start); dist={start:0}; q=deque([start])
    while q:
        u=q.popleft()
        for v in g.neighbors(u):
            if v not in dist:
                dist[v]=dist[u]+1; q.append(v)
    return dist

def dfs(g,start):
    _check(g,start); seen=set(); order=[]
    stack=[start]
    while stack:
        u=stack.pop()
        if u in seen: continue
        seen.add(u); order.append(u)
        for v in reversed(g.neighbors(u)):
            if v not in seen: stack.append(v)
    return order

def connected_components(g):
    ug=g.to_undirected() if g.directed else g
    seen=set(); comps=[]
    for n in ug.nodes:
        if n not in seen:
            comp=set(bfs(ug,n)); seen|=comp; comps.append(comp)
    return sorted(comps,key=len,reverse=True)

def strongly_connected_components(g):
    # Kosaraju
    visited=set(); order=[]
    def visit(u):
        stack=[(u,False)]
        while stack:
            node,processed=stack.pop()
            if processed:
                order.append(node); continue
            if node in visited: continue
            visited.add(node); stack.append((node,True))
            for v in g.neighbors(node):
                if v not in visited: stack.append((v,False))
    for n in g.nodes: visit(n)
    rg=g.reverse(); seen=set(); comps=[]
    for n in reversed(order):
        if n not in seen:
            comp=set(bfs(rg,n))-seen; seen|=comp; comps.append(comp)
    return sorted(comps,key=len,reverse=True)

def topological_sort(g):
    if not g.directed: raise ValueError("topological sort requires directed graph")
    indeg={n:g.in_degree(n) for n in g.nodes}
    q=deque(sorted([n for n,d in indeg.items() if d==0],key=str)); out=[]
    while q:
        u=q.popleft(); out.append(u)
        for v in g.neighbors(u):
            indeg[v]-=1
            if indeg[v]==0: q.append(v)
    if len(out)!=len(g): raise CycleError("graph has a cycle")
    return out

def has_cycle(g):
    if g.directed:
        try:
            topological_sort(g); return False
        except CycleError:
            return True
    seen=set()
    for start in g.nodes:
        if start in seen: continue
        stack=[(start,None)]
        while stack:
            u,parent=stack.pop()
            if u in seen: continue
            seen.add(u)
            for v in g.neighbors(u):
                if v==u: return True
                if v not in seen: stack.append((v,u))
                elif v!=parent: return True
    return False

def dijkstra(g,start):
    _check(g,start)
    dist={n:float('inf') for n in g.nodes}; prev={}; dist[start]=0.0
    pq=[(0.0,0,start)]; counter=1; visited=set()
    while pq:
        d,_,u=heapq.heappop(pq)
        if u in visited: continue
        visited.add(u)
        for v in g.neighbors(u):
            w=g.weight(u,v)
            if w<0: raise ValueError("dijkstra requires non-negative weights")
            nd=d+w
            if nd<dist[v]:
                dist[v]=nd; prev[v]=u
                heapq.heappush(pq,(nd,counter,v)); counter+=1
    return dist,prev

def shortest_path(g,start,target,weighted=True):
    _check(g,start); _check(g,target)
    if start==target: return [start]
    if weighted:
        dist,prev=dijkstra(g,start)
        if dist[target]==float('inf'): raise NoPathError(f"no path {start!r}->{target!r}")
        path=[target]
        while path[-1]!=start: path.append(prev[path[-1]])
        return list(reversed(path))
    else:
        prev={start:None}; q=deque([start])
        while q:
            u=q.popleft()
            for v in g.neighbors(u):
                if v not in prev:
                    prev[v]=u
                    if v==target:
                        path=[v]
                        while path[-1]!=start: path.append(prev[path[-1]])
                        return list(reversed(path))
                    q.append(v)
        raise NoPathError(f"no path {start!r}->{target!r}")

def shortest_path_length(g,start,target,weighted=True):
    path=shortest_path(g,start,target,weighted)
    if not weighted: return len(path)-1
    return sum(g.weight(a,b) for a,b in zip(path,path[1:]))

def bellman_ford(g,start):
    _check(g,start)
    dist={n:float('inf') for n in g.nodes}; dist[start]=0.0; prev={}
    edges=[]
    for e in g.edges:
        edges.append((e.source,e.target,e.weight))
        if not g.directed and e.source!=e.target:
            edges.append((e.target,e.source,e.weight))
    for _ in range(max(0,len(g)-1)):
        updated=False
        for u,v,w in edges:
            if dist[u]!=float('inf') and dist[u]+w<dist[v]:
                dist[v]=dist[u]+w; prev[v]=u; updated=True
        if not updated: break
    for u,v,w in edges:
        if dist[u]!=float('inf') and dist[u]+w<dist[v]-1e-12:
            raise CycleError("negative cycle detected")
    return dist,prev

def floyd_warshall(g):
    nodes=g.nodes; idx={n:i for i,n in enumerate(nodes)}; n=len(nodes)
    dist=[[float('inf')]*n for _ in range(n)]
    for i in range(n): dist[i][i]=0.0
    for e in g.edges:
        i,j=idx[e.source],idx[e.target]; dist[i][j]=min(dist[i][j],e.weight)
        if not g.directed: dist[j][i]=min(dist[j][i],e.weight)
    for k in range(n):
        dk=dist[k]
        for i in range(n):
            dik=dist[i][k]
            if dik==float('inf'): continue
            di=dist[i]
            for j in range(n):
                nd=dik+dk[j]
                if nd<di[j]: di[j]=nd
    return {nodes[i]:{nodes[j]:dist[i][j] for j in range(n)} for i in range(n)}

def minimum_spanning_tree(g):
    """Prim's algorithm; returns list of (u,v,weight)."""
    if len(g)==0: return []
    ug=g.to_undirected() if g.directed else g
    start=ug.nodes[0]; visited={start}; pq=[]; counter=0
    for v in ug.neighbors(start):
        heapq.heappush(pq,(ug.weight(start,v),counter,start,v)); counter+=1
    mst=[]
    while pq and len(visited)<len(ug):
        w,_,u,v=heapq.heappop(pq)
        if v in visited: continue
        visited.add(v); mst.append((u,v,w))
        for nb in ug.neighbors(v):
            if nb not in visited:
                heapq.heappush(pq,(ug.weight(v,nb),counter,v,nb)); counter+=1
    return mst

def is_connected(g):
    if len(g)<=1: return True
    return len(connected_components(g))==1

def is_tree(g):
    return is_connected(g) and g.edge_count()==len(g)-1 and not g.self_loops()
