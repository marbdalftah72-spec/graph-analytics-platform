"""Runnable example: python3 examples/demo.py (from project root)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from graph_analytics import GraphAnalyticsAPI

def main():
    api = GraphAnalyticsAPI()
    print(api.handle("generate", {"name": "ba", "kind": "barabasi_albert", "n": 30, "m": 2, "seed": 42}))
    print(api.summary("ba"))
    print(api.centrality("ba", "pagerank", top=3))
    print(api.communities("ba"))
    print(api.report_markdown("ba"))

if __name__ == "__main__":
    main()
