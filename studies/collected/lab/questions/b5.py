"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("eased_exponential", side, side, stream=10415, seed=seed, bend=0.4)
