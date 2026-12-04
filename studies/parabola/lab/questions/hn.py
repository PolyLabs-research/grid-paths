"""Written by gridpaths.asking: the reading of one grid, 0.0441942 times as tall as wide."""

from gridpaths import reading

ROOT = 0.21022410381342865  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("half_normal", rows, cols, stream=10485, seed=seed)
