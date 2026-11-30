"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("bernoulli", side, side, stream=10341, seed=seed, p=0.03)
