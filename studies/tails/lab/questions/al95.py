"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("asymmetric_laplace", side, side, stream=10495, seed=seed, kappa=0.95)
