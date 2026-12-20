"""Command-line interface."""
from __future__ import annotations
import argparse, json, sys
from .api import GraphAnalyticsAPI
from .generators import karate_like, erdos_renyi, barabasi_albert, path_graph, complete_graph
from .reporting import markdown_report, json_report
from .persistence import load_json, load_edge_list, save_json
from .visualization import ascii_summary, to_dot, degree_histogram
from .algorithms import shortest_path
from .io_formats import parse_edge_list

def _load(path,directed=False):
    if path.endswith(".json"): return load_json(path)
    return load_edge_list(path,directed=directed)

def build_parser():
    p=argparse.ArgumentParser(prog="graph-analytics",description="Graph Analytics Platform")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("demo",help="run demo analysis")
    a=sub.add_parser("analyze",help="analyze a graph file (.json or edge list)")
    a.add_argument("file"); a.add_argument("--directed",action="store_true")
    a.add_argument("--format",choices=["markdown","json","ascii"],default="markdown")
    s=sub.add_parser("stats",help="summary stats for a graph file")
    s.add_argument("file"); s.add_argument("--directed",action="store_true")
    sp=sub.add_parser("shortest",help="shortest path in a graph file")
    sp.add_argument("file"); sp.add_argument("start"); sp.add_argument("target")
    sp.add_argument("--directed",action="store_true")
    gen=sub.add_parser("generate",help="generate a graph and print edge list / save JSON")
    gen.add_argument("kind",choices=["path","complete","erdos-renyi","barabasi-albert","demo"])
    gen.add_argument("--n",type=int,default=10); gen.add_argument("--seed",type=int,default=42)
    gen.add_argument("--out",default=None)
    d=sub.add_parser("dot",help="export DOT for a graph file")
    d.add_argument("file"); d.add_argument("--directed",action="store_true")
    return p

def _coerce(tok):
    try: return int(tok)
    except ValueError: return tok

def main(argv=None):
    args=build_parser().parse_args(argv)
    try:
        if args.cmd=="demo":
            g=karate_like(); print(markdown_report(g)); print(ascii_summary(g))
            print("\nDegree histogram:\n"+degree_histogram(g))
        elif args.cmd=="analyze":
            g=_load(args.file,args.directed)
            print(json_report(g) if args.format=="json" else
                  ascii_summary(g) if args.format=="ascii" else markdown_report(g))
        elif args.cmd=="stats":
            api=GraphAnalyticsAPI(); g=_load(args.file,args.directed)
            api._graphs["g"]=g; print(json.dumps(api.summary("g"),indent=2,default=str))
        elif args.cmd=="shortest":
            g=_load(args.file,args.directed)
            path=shortest_path(g,_coerce(args.start),_coerce(args.target))
            print(" -> ".join(str(x) for x in path))
        elif args.cmd=="generate":
            builders={"path":lambda:path_graph(args.n),"complete":lambda:complete_graph(args.n),
                      "erdos-renyi":lambda:erdos_renyi(args.n,0.3,seed=args.seed),
                      "barabasi-albert":lambda:barabasi_albert(args.n,2,seed=args.seed),
                      "demo":karate_like}
            g=builders[args.kind]()
            if args.out:
                save_json(g,args.out); print(f"saved {args.out}: {len(g)} nodes, {g.edge_count()} edges")
            else:
                for e in g.edges: print(e.source,e.target,e.weight)
        elif args.cmd=="dot":
            print(to_dot(_load(args.file,args.directed)))
    except Exception as exc:
        print(f"error: {exc}",file=sys.stderr); return 1
    return 0

if __name__=="__main__":
    raise SystemExit(main())
