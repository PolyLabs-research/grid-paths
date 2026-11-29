"""Written by studies/instrument/look.py: the reading of one square grid."""

from gridpaths import reading


def run(side, seed):
    return reading('geometric', side, side, stream=10006, seed=seed, q=0.5)
