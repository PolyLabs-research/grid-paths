"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("poisson", side, side, stream=10034, seed=seed, mean=2.0)
