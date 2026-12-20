"""Exceptions for graph analytics."""
class GraphError(Exception):
    """Base error."""
class NodeNotFoundError(GraphError, KeyError):
    pass
class EdgeNotFoundError(GraphError, KeyError):
    pass
class DuplicateNodeError(GraphError, ValueError):
    pass
class DuplicateEdgeError(GraphError, ValueError):
    pass
class ValidationError(GraphError, ValueError):
    pass
class NoPathError(GraphError):
    pass
class CycleError(GraphError):
    pass
