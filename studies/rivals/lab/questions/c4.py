"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("beta", side, side, stream=10353, seed=seed, a=2.0, b=5.0)
