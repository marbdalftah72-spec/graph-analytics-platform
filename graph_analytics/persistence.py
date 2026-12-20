"""Persistence: JSON files and a small on-disk catalog."""
from __future__ import annotations
import json, os, hashlib, time
from pathlib import Path
from .io_formats import to_dict, from_dict, to_edge_list, parse_edge_list

def save_json(g,path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(to_dict(g),indent=2,default=str),encoding="utf-8")
    return str(p)

def load_json(path):
    return from_dict(json.loads(Path(path).read_text(encoding="utf-8")))

def save_edge_list(g,path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(to_edge_list(g),encoding="utf-8"); return str(p)

def load_edge_list(path,directed=False):
    return parse_edge_list(Path(path).read_text(encoding="utf-8"),directed=directed)

def graph_fingerprint(g):
    payload=json.dumps(to_dict(g),sort_keys=True,default=str).encode()
    return hashlib.sha256(payload).hexdigest()

class GraphStore:
    """Directory-backed catalog of named graphs (JSON)."""
    def __init__(self,directory):
        self.dir=Path(directory); self.dir.mkdir(parents=True,exist_ok=True)
        self.index_path=self.dir/"index.json"
        self._index=self._load_index()
    def _load_index(self):
        if self.index_path.exists():
            return json.loads(self.index_path.read_text(encoding="utf-8"))
        return {}
    def _save_index(self):
        self.index_path.write_text(json.dumps(self._index,indent=2),encoding="utf-8")
    def put(self,name,g):
        safe="".join(c if c.isalnum() or c in "-_" else "_" for c in name)
        path=self.dir/f"{safe}.json"; save_json(g,path)
        self._index[name]={"file":path.name,"nodes":len(g),"edges":g.edge_count(),
                           "fingerprint":graph_fingerprint(g),"saved_at":int(time.time())}
        self._save_index(); return name
    def get(self,name):
        if name not in self._index: raise KeyError(name)
        return load_json(self.dir/self._index[name]["file"])
    def list(self): return sorted(self._index.keys())
    def delete(self,name):
        if name not in self._index: raise KeyError(name)
        p=self.dir/self._index[name]["file"]
        if p.exists(): p.unlink()
        del self._index[name]; self._save_index()
    def info(self,name):
        if name not in self._index: raise KeyError(name)
        return dict(self._index[name])
