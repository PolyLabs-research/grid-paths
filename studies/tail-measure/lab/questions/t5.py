"""Written by gridpaths.asking: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading("student_t", side, side, stream=10504, seed=seed, df=5.0)
