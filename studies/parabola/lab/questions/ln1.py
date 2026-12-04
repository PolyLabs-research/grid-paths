"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("lognormal", side, side, stream=10480, seed=seed, sigma=0.31426)
