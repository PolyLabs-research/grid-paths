"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("two_piece", side, side, stream=10512, seed=seed, b=0.274019, low=2.0, up=4.0)
