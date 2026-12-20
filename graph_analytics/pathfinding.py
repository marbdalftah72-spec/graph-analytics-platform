"""Advanced pathfinding."""
from __future__ import annotations
import heapq
from collections import deque
from .exceptions import NoPathError, NodeNotFoundError
from .algorithms import shortest_path

def astar(g,start,target,heuristic=None):
    if start not in g: raise NodeNotFoundError(start)
    if target not in g: raise NodeNotFoundError(target)
    h=heuristic or (lambda n,t:0.0)
    open_pq=[(h(start,target),0,start)]; counter=1
    came={}; gscore={start:0.0}; closed=set()
    while open_pq:
        _,_,u=heapq.heappop(open_pq)
        if u==target:
            path=[u]
            while path[-1] in came: path.append(came[path[-1]])
            return list(reversed(path))
        if u in closed: continue
        closed.add(u)
        for v in g.neighbors(u):
            ng=gscore[u]+g.weight(u,v)
            if ng<gscore.get(v,float('inf')):
                gscore[v]=ng; came[v]=u
                heapq.heappush(open_pq,(ng+h(v,target),counter,v)); counter+=1
    raise NoPathError(f"no path {start!r}->{target!r}")

def bidirectional_bfs(g,start,target):
    if start==target: return [start]
    ug=g  # respect direction for forward, predecessors for backward
    front={start:None}; back={target:None}
    fq=deque([start]); bq=deque([target])
    def build(meet):
        path=[]; cur=meet
        while cur is not None:
            path.append(cur); cur=front[cur]
        path=list(reversed(path)); cur=back[meet]
        while cur is not None:
            path.append(cur); cur=back[cur]
        return path
    while fq and bq:
        for _ in range(len(fq)):
            u=fq.popleft()
            for v in g.neighbors(u):
                if v not in front:
                    front[v]=u
                    if v in back: return build(v)
                    fq.append(v)
        for _ in range(len(bq)):
            u=bq.popleft()
            for v in g.predecessors(u):
                if v not in back:
                    back[v]=u
                    if v in front: return build(v)
                    bq.append(v)
    raise NoPathError(f"no path {start!r}->{target!r}")

def all_simple_paths(g,start,target,cutoff=None):
    results=[]
    def dfs(u,path,seen):
        if cutoff is not None and len(path)-1>cutoff: return
        if u==target:
            results.append(list(path)); return
        for v in g.neighbors(u):
            if v not in seen:
                seen.add(v); path.append(v); dfs(v,path,seen); path.pop(); seen.remove(v)
    dfs(start,[start],{start})
    return results

def k_shortest_simple_paths(g,start,target,k=3):
    paths=all_simple_paths(g,start,target)
    def cost(p): return sum(g.weight(a,b) for a,b in zip(p,p[1:]))
    return sorted(paths,key=cost)[:k]

def reachable(g,start):
    from .algorithms import bfs
    return set(bfs(g,start))

def eccentricity(g,node):
    from .algorithms import bfs_levels
    dist=bfs_levels(g,node)
    return max(dist.values()) if dist else 0
