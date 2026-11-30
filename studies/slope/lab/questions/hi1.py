"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("gamma", side, side, stream=10428, seed=seed, shape=0.848528137423857)
