"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("mixed_exponential", side, side, stream=10028, seed=seed, p=0.5, ratio=4.0)
