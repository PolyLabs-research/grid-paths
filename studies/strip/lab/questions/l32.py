"""Written by gridpaths.asking: the reading of one grid, 0.03125 times as tall as wide."""

from gridpaths import reading

ROOT = 0.1767766952966369  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("laplace", rows, cols, stream=10401, seed=seed)
