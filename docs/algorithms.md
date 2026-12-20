# Algorithms Notes

| Capability | Algorithm | Complexity (typical) |
|---|---|---|
| Traversal | BFS / DFS | O(V+E) |
| Components | BFS; Kosaraju for SCC | O(V+E) |
| Topological sort | Kahn | O(V+E) |
| Single-source shortest path | Dijkstra (non-negative), Bellman–Ford (negative ok) | O(E log V), O(VE) |
| All-pairs | Floyd–Warshall | O(V^3) |
| MST | Prim | O(E log V) |
| Betweenness | Brandes (unweighted) | O(VE) |
| PageRank | Power iteration with dangling-node redistribution | O(iter·(V+E)) |
| Communities | Label propagation + modularity scoring | O(iter·E) |
| Clustering / triangles | Neighbor-pair checks / triple enumeration | O(sum deg^2) / O(V^3) worst |
| A* | Heap search with caller heuristic (default 0 = Dijkstra) | heuristic-dependent |

Notes: closeness uses the Wasserman–Faust correction so disconnected graphs
still score sensibly. Undirected self-loops count twice toward degree.
