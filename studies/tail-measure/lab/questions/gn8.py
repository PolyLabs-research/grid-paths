"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("generalized_normal", side, side, stream=10505, seed=seed, shape=8.0)
