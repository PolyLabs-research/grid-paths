"""Written by gridpaths.asking: the reading of one grid, 0.00552427 times as tall as wide."""

from gridpaths import reading

ROOT = 0.07432544468767006  # the square root of rows over columns


def run(side, seed):
    rows, cols = max(1, round(side * ROOT)), max(1, round(side / ROOT))
    return reading("student_t", rows, cols, stream=10460, seed=seed, df=5.0)
