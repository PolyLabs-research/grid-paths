"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("weibull", side, side, stream=10031, seed=seed, c=1.5)
