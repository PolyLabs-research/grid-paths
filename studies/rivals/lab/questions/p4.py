"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("negative_binomial", side, side, stream=10343, seed=seed, q=0.1, r=2.0)
