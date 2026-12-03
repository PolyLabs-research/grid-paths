"""Written by gridpaths.asking: the reading of one grid, 0.015625 times as tall as wide."""

from gridpaths import reading

ROOT = 0.125  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("weibull", rows, cols, stream=10472, seed=seed, c=2.41032)
