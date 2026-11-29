"""The best-path world: a grid of random numbers and the best total a right-and-up path collects.

    from gridpaths import reading
    reading("uniform", rows=1000, cols=1000, stream=1, seed=1)

See `world` for the world itself and `kinds` for the kinds of number a grid can hold.
"""

from gridpaths.kinds import KINDS, Kind, kind
from gridpaths.world import best_total, best_total_of, generator, reading

__all__ = ["KINDS", "Kind", "best_total", "best_total_of", "generator", "kind", "reading"]
