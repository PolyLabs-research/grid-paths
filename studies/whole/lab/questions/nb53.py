"""Written by gridpaths.asking: the reading of one grid, 0.125 times as tall as wide."""

from gridpaths import reading

ROOT = 0.3535533905932738  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("negative_binomial", rows, cols, stream=10490, seed=seed, q=0.3, r=5.0)
