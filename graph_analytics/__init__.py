"""Graph Analytics Platform — pure-stdlib graph analysis."""
from .graph import Graph, Edge
from .api import GraphAnalyticsAPI
from .exceptions import GraphError, NodeNotFoundError, NoPathError, CycleError, ValidationError
from . import (algorithms, centrality, metrics, community, clustering, generators,
               pathfinding, validation, io_formats, persistence, visualization, reporting)
__version__="1.0.0"
__all__=["Graph","Edge","GraphAnalyticsAPI","GraphError","NodeNotFoundError",
         "NoPathError","CycleError","ValidationError","algorithms","centrality",
         "metrics","community","clustering","generators","pathfinding","validation",
         "io_formats","persistence","visualization","reporting","__version__"]
