# CLI Guide

Entry point: `python3 -m graph_analytics <command>` (or `graph_analytics.cli:main`).

```bash
python3 -m graph_analytics demo
python3 -m graph_analytics generate erdos-renyi --n 30 --seed 7 --out er.json
python3 -m graph_analytics analyze er.json --format json|markdown|ascii
python3 -m graph_analytics stats er.json
python3 -m graph_analytics shortest er.json 0 5
python3 -m graph_analytics dot er.json > er.dot
```

Graph files may be JSON (platform format) or plain edge lists
(`source target [weight]` per line, `#` comments). Use `--directed` for
directed edge lists. Exit code is non-zero with an `error:` message on failure.
