"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("generalized_normal", side, side, stream=10494, seed=seed, shape=4.0)
