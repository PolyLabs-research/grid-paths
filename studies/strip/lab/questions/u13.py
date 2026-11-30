"""Written by gridpaths.asking: the reading of one grid, 0.0110485 times as tall as wide."""

from gridpaths import reading

ROOT = 0.10511205190671433  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("uniform", rows, cols, stream=10397, seed=seed)
