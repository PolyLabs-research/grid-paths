"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("poisson", side, side, stream=10342, seed=seed, mean=0.15)
