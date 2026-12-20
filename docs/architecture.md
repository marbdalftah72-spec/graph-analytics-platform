# Architecture

Layers, bottom to top:

1. `exceptions`, `utils` — shared errors and numeric helpers.
2. `graph` — the `Graph`/`Edge` core model (adjacency + reverse adjacency).
3. Analysis subsystems, each depending only on the core:
   `algorithms`, `pathfinding`, `centrality`, `metrics`, `community`,
   `clustering`, `generators`, `validation`.
4. Boundary subsystems: `io_formats`, `persistence`, `visualization`,
   `reporting`.
5. Facades: `api.GraphAnalyticsAPI` (named graphs, JSON-friendly results,
   RPC-style `handle`) and `cli` (argparse subcommands).

Design rules: standard library only; analysis functions are pure (they do not
mutate the input graph except where documented, e.g. `girvan_newman_step`);
results are plain dicts/lists/numbers so they serialize to JSON directly.
