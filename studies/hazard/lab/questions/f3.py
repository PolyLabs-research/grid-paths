"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("lomax", side, side, stream=10029, seed=seed, alpha=8.0)
