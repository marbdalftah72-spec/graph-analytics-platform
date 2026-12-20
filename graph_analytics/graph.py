"""Core graph data structure."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, Hashable, Iterable, Iterator, List, Optional, Set, Tuple
from .exceptions import NodeNotFoundError, EdgeNotFoundError, DuplicateNodeError
from .utils import ensure_hashable

@dataclass(frozen=True)
class Edge:
    source: Hashable
    target: Hashable
    weight: float = 1.0
    attrs: tuple = ()  # tuple of (k,v) for hashability; use graph edge_attrs for rich data

class Graph:
    """Weighted graph, directed or undirected, with node/edge attributes."""
    def __init__(self, directed=False, name="graph"):
        self.directed=bool(directed); self.name=name
        self._adj: Dict[Hashable, Dict[Hashable,float]]={}
        self._radj: Dict[Hashable, Dict[Hashable,float]]={}
        self._node_attrs: Dict[Hashable, Dict[str,Any]]={}
        self._edge_attrs: Dict[Tuple[Hashable,Hashable], Dict[str,Any]]={}

    # nodes
    def add_node(self,node,**attrs):
        ensure_hashable(node)
        if node not in self._adj:
            self._adj[node]={}; self._radj[node]={}; self._node_attrs[node]={}
        self._node_attrs[node].update(attrs)
        return node
    def add_nodes(self,nodes):
        for n in nodes:
            if isinstance(n,tuple) and len(n)==2 and isinstance(n[1],dict):
                self.add_node(n[0],**n[1])
            else:
                self.add_node(n)
        return self
    def has_node(self,node): return node in self._adj
    def __contains__(self,node): return node in self._adj
    def __len__(self): return len(self._adj)
    def __iter__(self): return iter(self._adj)
    @property
    def nodes(self): return list(self._adj.keys())
    def node_attrs(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        return dict(self._node_attrs[node])
    def set_node_attr(self,node,key,value):
        if node not in self._adj: raise NodeNotFoundError(node)
        self._node_attrs[node][key]=value
    def remove_node(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        for nb in list(self._adj[node]):
            self._radj[nb].pop(node,None)
            self._edge_attrs.pop((node,nb),None); self._edge_attrs.pop((nb,node),None)
        for nb in list(self._radj[node]):
            self._adj[nb].pop(node,None)
            self._edge_attrs.pop((nb,node),None)
        del self._adj[node]; del self._radj[node]; del self._node_attrs[node]

    # edges
    def add_edge(self,u,v,weight=1.0,**attrs):
        self.add_node(u); self.add_node(v)
        w=float(weight)
        self._adj[u][v]=w; self._radj[v][u]=w
        self._edge_attrs[(u,v)]=dict(attrs)
        if not self.directed and u!=v:
            self._adj[v][u]=w; self._radj[u][v]=w
            self._edge_attrs[(v,u)]=dict(attrs)
        return self
    def add_edges(self,edges):
        for e in edges:
            if len(e)==2: self.add_edge(e[0],e[1])
            elif len(e)==3: self.add_edge(e[0],e[1],e[2])
            else: raise ValueError(f"bad edge {e!r}")
        return self
    def has_edge(self,u,v):
        return u in self._adj and v in self._adj[u]
    def weight(self,u,v):
        if not self.has_edge(u,v): raise EdgeNotFoundError((u,v))
        return self._adj[u][v]
    def edge_attrs(self,u,v):
        if not self.has_edge(u,v): raise EdgeNotFoundError((u,v))
        return dict(self._edge_attrs.get((u,v),{}))
    def remove_edge(self,u,v):
        if not self.has_edge(u,v): raise EdgeNotFoundError((u,v))
        del self._adj[u][v]; del self._radj[v][u]; self._edge_attrs.pop((u,v),None)
        if not self.directed and u!=v and self.has_edge(v,u):
            del self._adj[v][u]; del self._radj[u][v]; self._edge_attrs.pop((v,u),None)
    @property
    def edges(self):
        out=[]; seen=set()
        for u in self._adj:
            for v,w in self._adj[u].items():
                if not self.directed:
                    key=frozenset((u,v)) if u!=v else (u,v)
                    if key in seen: continue
                    seen.add(key)
                out.append(Edge(u,v,w))
        return out
    def edge_count(self): return len(self.edges)
    def neighbors(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        return list(self._adj[node].keys())
    def predecessors(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        return list(self._radj[node].keys())
    def successors(self,node): return self.neighbors(node)
    def degree(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        if self.directed: return len(self._adj[node])+len(self._radj[node])
        # self-loop counts twice conventionally
        return len(self._adj[node]) + (1 if node in self._adj[node] else 0)
    def in_degree(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        return len(self._radj[node])
    def out_degree(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        return len(self._adj[node])
    def weighted_degree(self,node):
        if node not in self._adj: raise NodeNotFoundError(node)
        return sum(self._adj[node].values()) + (sum(self._radj[node].values()) if self.directed else 0)
    def adjacency(self):
        return {u:dict(vs) for u,vs in self._adj.items()}
    def copy(self):
        g=Graph(self.directed,self.name)
        for n in self.nodes: g.add_node(n,**self._node_attrs[n])
        for e in self.edges: g.add_edge(e.source,e.target,e.weight,**self._edge_attrs.get((e.source,e.target),{}))
        return g
    def subgraph(self,nodes):
        nodes=list(nodes); s=set(nodes)
        g=Graph(self.directed,f"{self.name}-sub")
        for n in nodes:
            if n in self._adj: g.add_node(n,**self._node_attrs[n])
        for e in self.edges:
            if e.source in s and e.target in s:
                g.add_edge(e.source,e.target,e.weight)
        return g
    def reverse(self):
        g=Graph(True,f"{self.name}-rev")
        for n in self.nodes: g.add_node(n,**self._node_attrs[n])
        for e in self.edges: g.add_edge(e.target,e.source,e.weight)
        return g
    def to_undirected(self):
        g=Graph(False,self.name)
        for n in self.nodes: g.add_node(n,**self._node_attrs[n])
        for e in self.edges: g.add_edge(e.source,e.target,e.weight)
        return g
    def self_loops(self):
        return [n for n in self.nodes if self.has_edge(n,n)]
    def isolated_nodes(self):
        return [n for n in self.nodes if self.degree(n)==0]
    def __repr__(self):
        return f"Graph(name={self.name!r}, directed={self.directed}, nodes={len(self)}, edges={self.edge_count()})"
