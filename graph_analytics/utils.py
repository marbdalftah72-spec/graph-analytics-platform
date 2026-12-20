"""Utilities."""
from __future__ import annotations
import math, random
from typing import Iterable, Hashable

def ensure_hashable(v):
    try:
        hash(v)
    except TypeError as e:
        raise TypeError(f"unhashable node id: {v!r}") from e
    return v

def mean(xs):
    xs=list(xs); return sum(xs)/len(xs) if xs else 0.0

def median(xs):
    xs=sorted(xs)
    if not xs: return 0.0
    m=len(xs)//2
    return float(xs[m]) if len(xs)%2 else (xs[m-1]+xs[m])/2

def variance(xs):
    xs=list(xs)
    if len(xs)<2: return 0.0
    mu=mean(xs); return sum((x-mu)**2 for x in xs)/len(xs)

def stddev(xs):
    return math.sqrt(variance(xs))

def normalize_scores(scores):
    if not scores: return {}
    total=sum(scores.values())
    if total==0: return {k:0.0 for k in scores}
    return {k:v/total for k,v in scores.items()}

def top_k(scores,k=10):
    return sorted(scores.items(),key=lambda kv:(-kv[1],str(kv[0])))[:k]

def seeded_random(seed=None):
    return random.Random(seed)

def chunked(seq,n):
    seq=list(seq)
    for i in range(0,len(seq),n):
        yield seq[i:i+n]
