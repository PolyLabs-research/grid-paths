"""Written by gridpaths.asking: the reading of one grid, 0.5 times as tall as wide."""

from gridpaths import reading

ROOT = 0.7071067811865476  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("uniform", rows, cols, stream=10369, seed=seed)
