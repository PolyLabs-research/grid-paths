"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("gamma", side, side, stream=10020, seed=seed, shape=5.656854249492381)
