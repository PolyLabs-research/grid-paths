"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("two_piece", side, side, stream=10513, seed=seed, b=3.649377, low=4.0, up=2.0)
