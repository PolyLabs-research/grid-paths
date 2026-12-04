"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("beta", side, side, stream=10492, seed=seed, a=2.0, b=2.0)
