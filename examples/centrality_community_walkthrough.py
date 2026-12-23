"""Walkthrough: centrality ranking + community detection on a small network.

Run from the repository root:
    python3 examples/centrality_community_walkthrough.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from graph_analytics import Graph, centrality, community


def build_network() -> Graph:
    """Two triangles joined by a single bridge node (3)."""
    g = Graph()
    g.add_edges([(0, 1), (1, 2), (2, 0), (2, 3), (3, 4),
                 (4, 5), (5, 6), (6, 4)])
    return g


def main() -> dict:
    g = build_network()
    ranks = centrality.pagerank(g)
    top = sorted(ranks.items(), key=lambda kv: kv[1], reverse=True)[:3]
    groups = community.label_propagation(g, seed=42)
    print("Top PageRank nodes:", [(n, round(s, 4)) for n, s in top])
    print("Communities:", groups)
    print("Modularity:", round(community.modularity(g, groups), 4))
    return {"top": top, "communities": groups}


if __name__ == "__main__":
    main()
