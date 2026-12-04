"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("beta", side, side, stream=10481, seed=seed, a=3.0, b=4.9118)
