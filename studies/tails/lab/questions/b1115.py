"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("beta", side, side, stream=10497, seed=seed, a=1.0, b=1.15)
