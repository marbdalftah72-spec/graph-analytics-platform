"""Text / DOT / SVG visualization (no external deps)."""
from __future__ import annotations
import math, html

def to_dot(g):
    kind="digraph" if g.directed else "graph"
    arrow="->" if g.directed else "--"
    lines=[f'{kind} "{g.name}" {{']
    for n in g.nodes:
        lines.append(f'  "{n}";')
    for e in g.edges:
        lines.append(f'  "{e.source}" {arrow} "{e.target}" [weight={e.weight}];')
    lines.append("}")
    return "\n".join(lines)+"\n"

def ascii_summary(g,width=60):
    lines=[f"Graph: {g.name} ({'directed' if g.directed else 'undirected'})",
           f"Nodes: {len(g)}  Edges: {g.edge_count()}","-"*min(width,60)]
    for n in g.nodes:
        neigh=", ".join(str(v) for v in g.neighbors(n))
        lines.append(f"{n} (deg {g.degree(n)}): {neigh}")
    return "\n".join(lines)

def circular_layout(g,radius=200,center=(250,250)):
    nodes=g.nodes; pos={}
    for i,n in enumerate(nodes):
        ang=2*math.pi*i/max(1,len(nodes))
        pos[n]=(center[0]+radius*math.cos(ang),center[1]+radius*math.sin(ang))
    return pos

def to_svg(g,width=500,height=500):
    pos=circular_layout(g,radius=min(width,height)/2-50,center=(width/2,height/2))
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
           f'<rect width="100%" height="100%" fill="white"/>']
    for e in g.edges:
        x1,y1=pos[e.source]; x2,y2=pos[e.target]
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#888"/>')
    for n,(x,y) in pos.items():
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="#3b82f6"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" fill="white" font-size="11">{html.escape(str(n))}</text>')
    parts.append("</svg>")
    return "\n".join(parts)

def degree_histogram(g):
    from .metrics import degree_distribution
    dist=degree_distribution(g)
    if not dist: return "(empty)"
    maxc=max(dist.values()); lines=[]
    for d in sorted(dist):
        bar="#"*int(40*dist[d]/maxc)
        lines.append(f"{d:>3}: {bar} {dist[d]}")
    return "\n".join(lines)
