"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("two_piece", side, side, stream=10511, seed=seed, b=0.266901, low=3.0, up=0.0)
