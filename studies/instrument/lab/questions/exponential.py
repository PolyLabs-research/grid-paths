"""Written by studies/instrument/look.py: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading('exponential', side, side, stream=10001, seed=seed)
