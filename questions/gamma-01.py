"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("gamma", side, side, stream=10012, seed=seed, shape=0.3535533905932738)
