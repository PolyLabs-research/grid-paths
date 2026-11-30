"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("half_normal", side, side, stream=10352, seed=seed)
