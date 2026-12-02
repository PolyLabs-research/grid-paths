"""Written by gridpaths.asking: the reading of one grid, 0.015625 times as tall as wide."""

from gridpaths import reading

ROOT = 0.125  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("lognormal", rows, cols, stream=10467, seed=seed, sigma=0.16405)
