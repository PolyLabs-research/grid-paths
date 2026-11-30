"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("wavy_exponential", side, side, stream=10418, seed=seed, wave=-0.25)
