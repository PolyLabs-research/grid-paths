"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("negative_binomial", side, side, stream=10033, seed=seed, q=0.5, r=3.0)
