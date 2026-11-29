"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("gamma", side, side, stream=10021, seed=seed, shape=8.0)
