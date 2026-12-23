# Graph Analytics Platform

A pure–standard-library Python platform for building, analyzing,
validating, persisting, and reporting on graphs. No third-party dependencies.

## Features

- **Core graph model** — directed/undirected, weighted edges, node/edge
  attributes, subgraphs, reversal, copy (`graph.py`)
- **Algorithms** — BFS, DFS, connected / strongly-connected components,
  topological sort, cycle detection, Dijkstra, Bellman–Ford, Floyd–Warshall,
  Prim MST (`algorithms.py`), A*, bidirectional BFS, all/k shortest simple
  paths (`pathfinding.py`)
- **Centrality** — degree, closeness, betweenness (Brandes), PageRank,
  eigenvector, Katz (`centrality.py`)
- **Metrics** — density, degree stats/distribution, diameter, radius,
  average path length, reciprocity, assortativity (`metrics.py`)
- **Communities & clustering** — label propagation, modularity, community
  stats; local/average clustering, triangles, transitivity, k-core numbers
- **Generators** — path, cycle, complete, star, grid, complete bipartite,
  Erdős–Rényi, Barabási–Albert, random tree, Watts–Strogatz, demo graph
- **I/O & persistence** — edge list, CSV, adjacency matrix, JSON dict format,
  file save/load, directory-backed `GraphStore` catalog with fingerprints
- **Validation** — empty/isolated/self-loop/negative/non-finite/disconnected
  checks with structured issues
- **Visualization** — Graphviz DOT, ASCII summary, degree histogram, SVG
- **Reporting** — full analysis dict, Markdown report, JSON report
- **API-like interface** — `GraphAnalyticsAPI` with named graphs and an RPC-style
  `handle(method, params)` dispatch returning plain JSON-friendly data
- **CLI** — `demo`, `analyze`, `stats`, `shortest`, `generate`, `dot`

## Quick start

```bash
python3 -m graph_analytics demo
python3 -m graph_analytics generate barabasi-albert --n 50 --out ba.json
python3 -m graph_analytics analyze ba.json --format markdown
python3 -m graph_analytics shortest ba.json 0 10
printf "0 1\n1 2\n2 0\n" > tri.txt
python3 -m graph_analytics stats tri.txt
```

```python
from graph_analytics import GraphAnalyticsAPI

api = GraphAnalyticsAPI()
api.handle("generate", {"name": "demo", "kind": "demo"})
print(api.summary("demo"))
print(api.centrality("demo", "pagerank", top=3))
print(api.communities("demo"))
print(api.report_markdown("demo"))
```

```python
from graph_analytics import Graph, algorithms, centrality, reporting
g = Graph()
g.add_edges([(0, 1), (1, 2), (2, 0), (2, 3)])
print(algorithms.shortest_path(g, 0, 3))
print(centrality.pagerank(g))
print(reporting.markdown_report(g))
```

## Project layout

```
graph_analytics/   17 modules (core, algorithms, centrality, metrics,
                   community, clustering, generators, pathfinding,
                   validation, io_formats, persistence, visualization,
                   reporting, api, cli, exceptions, utils)
tests/             unittest suite (50+ tests)
docs/              architecture, API reference, CLI guide, algorithms notes
examples/          runnable example script
```

## Running tests

```bash
python3 -m unittest discover -s tests -v
```

## Requirements

Python 3.9+ standard library only.

## License

MIT — see [LICENSE](LICENSE).


---

## 🖼️ Project Snapshot

![Graph Analytics Platform cover](https://capsule-render.vercel.app/api?type=waving&color=0:42275a,100:734b6d&height=160&section=header&text=Graph%20Analytics%20Platform&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Graph Analytics Platform repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=graph-analytics-platform&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)

---

## Logo and Walkthrough

<p align="center">
  <img src="assets/logo.svg" alt="Graph Analytics Platform logo" width="180">
</p>

The hub-and-satellites mark in [`assets/logo.svg`](assets/logo.svg) reflects
the platform's centrality and community analysis; usage notes are in
[`docs/logo-and-visuals.md`](docs/logo-and-visuals.md). A runnable tour of
both ideas is in
[`examples/centrality_community_walkthrough.py`](examples/centrality_community_walkthrough.py):

```bash
python3 examples/centrality_community_walkthrough.py
```
