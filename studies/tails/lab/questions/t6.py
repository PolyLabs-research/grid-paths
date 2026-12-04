"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("student_t", side, side, stream=10493, seed=seed, df=6.0)
