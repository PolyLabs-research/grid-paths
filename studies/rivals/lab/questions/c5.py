"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("beta", side, side, stream=10354, seed=seed, a=5.0, b=2.0)
