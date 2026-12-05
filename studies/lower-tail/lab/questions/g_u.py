"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("two_piece", side, side, stream=10515, seed=seed, b=1.136791, low=0.0, up=4.0)
