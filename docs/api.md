# API Reference

## GraphAnalyticsAPI

```python
from graph_analytics import GraphAnalyticsAPI
api = GraphAnalyticsAPI()
```

| Method | Description |
|---|---|
| `create_graph(name, directed=False)` | Create empty named graph |
| `delete_graph(name)` / `list_graphs()` | Manage catalog |
| `add_node/add_edge/add_edges/remove_node/remove_edge` | Mutate a graph |
| `import_edge_list(name, text, directed=False)` | Parse edge-list text |
| `generate(name, kind, **params)` | path/cycle/complete/star/erdos_renyi/barabasi_albert/random_tree/grid/demo |
| `summary(name)` | Metrics summary dict |
| `analyze(name, top=5)` | Full analysis (centrality, communities, clustering, validation) |
| `report_markdown(name)` | Markdown report string |
| `validate(name, **kw)` | Structured validation issues |
| `shortest_path(name, start, target, weighted=True)` | Path, length, hops |
| `centrality(name, kind, top=10)` | degree/closeness/betweenness/pagerank/eigenvector |
| `communities(name, seed=42)` | Label propagation + modularity |
| `components(name)` / `clustering(name)` | Components / clustering stats |
| `export(name)` / `import_dict(name, data)` | JSON-dict round trip |
| `handle(method, params)` | RPC-style dispatch: `{"ok": True, "method": ..., "result": ...}` |

Unknown graphs raise `KeyError`; unknown methods/kinds raise `ValidationError`.
