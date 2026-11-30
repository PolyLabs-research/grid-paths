"""Written by gridpaths.asking: the reading of one grid, 0.25 times as tall as wide."""

from gridpaths import reading

ROOT = 0.5  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("eased_exponential", rows, cols, stream=10421, seed=seed, bend=-0.4)
