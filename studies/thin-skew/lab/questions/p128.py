"""Written by gridpaths.asking: the reading of one grid, 0.0078125 times as tall as wide."""

from gridpaths import reading

ROOT = 0.08838834764831845  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("poisson", rows, cols, stream=10469, seed=seed, mean=4.0)
