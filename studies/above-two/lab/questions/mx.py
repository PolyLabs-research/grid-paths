"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("mixed_exponential", side, side, stream=10502, seed=seed, p=0.2, ratio=3.0)
