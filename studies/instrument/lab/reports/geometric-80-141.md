# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.017 ± 0.023, a = -2.953 ± 1.3, b = -0.5751 ± 0.12.
- Refitted to every measured setting: c = 2 ± 0.0063, a = -4.127 ± 1, b = -0.6641 ± 0.058.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.84.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-80`, ledger entry 141 `9527822209f2` |
| Asked | 2026-11-29T17:22:48+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-80.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-80-141.jsonl` |
| Questions in this ledger | 9 (this was number 9); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.81 | 0.0961 | 0 |  |
| 150 | 100 | 1.85 | 0.0786 | 0 |  |
| 200 | 100 | 1.88 | 0.064 | 0 |  |
| 300 | 100 | 1.91 | 0.0488 | 0 |  |
| 400 | 100 | 1.92 | 0.0376 | 0 |  |
| 600 | 100 | 1.94 | 0.0319 | 0 |  |
| 800 | 100 | 1.95 | 0.0281 | 0 |  |
| 1200 | 100 | 1.96 | 0.021 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9979).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.017 ± 0.023, a = -2.953 ± 1.3, b = -0.5751 ± 0.12 | 0.9979 | yes |
| relaxation | 2.7 | c = 1.959 ± 0.0045, a = -0.2436 ± 0.015, tau = 197.3 ± 21 | 0.9937 | yes |
| logistic | 3.2 | c = 1.959 ± 0.0044, k = 0.005342 ± 0.00055, x0 = -371.9 ± 49 | 0.9929 | yes |
| logarithmic | 24 | a = 0.06323 ± 0.0025, b = 1.533 ± 0.015 | 0.9566 | yes |
| power | 28 | a = 1.568 ± 0.012, b = 0.03307 ± 0.0013 | 0.9517 | yes |
| linear | 170 | a = 0.000127 ± 5.9e-06, b = 1.843 ± 0.0034 | 0.7347 | yes |
| exponential | 170 | a = 1.845 ± 0.0033, b = 6.532e-05 ± 3e-06 | 0.7266 | yes |
| exponential_area | 310 | a = 1.875 ± 0.0025, b = 4.21e-08 ± 2.3e-09 | 0.5091 | yes |
| constant | 640 | a = 1.902 ± 0.002 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 18 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 154) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.97 to 2 | 145 `d1aac34025a0` |
| shifted_power | 3200 | 1.99 | 1.97 to 2.01 | 145 `d1aac34025a0` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.02 | 145 `d1aac34025a0` |
| relaxation | 2400 | 1.96 | 1.95 to 1.97 | 146 `fff6e4e95242` |
| relaxation | 3200 | 1.96 | 1.95 to 1.97 | 146 `fff6e4e95242` |
| relaxation | 4800 | 1.96 | 1.95 to 1.97 | 146 `fff6e4e95242` |
| logistic | 2400 | 1.96 | 1.95 to 1.97 | 147 `8fa87d7b6831` |
| logistic | 3200 | 1.96 | 1.95 to 1.97 | 147 `8fa87d7b6831` |
| logistic | 4800 | 1.96 | 1.95 to 1.97 | 147 `8fa87d7b6831` |
| logarithmic | 2400 | 2.03 | 2.01 to 2.04 | 148 `bb9ce5b50ca7` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.06 | 148 `bb9ce5b50ca7` |
| logarithmic | 4800 | 2.07 | 2.06 to 2.08 | 148 `bb9ce5b50ca7` |
| power | 2400 | 2.03 | 2.02 to 2.04 | 149 `e29cb575959d` |
| power | 3200 | 2.05 | 2.03 to 2.06 | 149 `e29cb575959d` |
| power | 4800 | 2.08 | 2.06 to 2.09 | 149 `e29cb575959d` |
| linear | 2400 | 2.15 | 2.13 to 2.17 | 150 `048e618d1656` |
| linear | 3200 | 2.25 | 2.22 to 2.28 | 150 `048e618d1656` |
| linear | 4800 | 2.45 | 2.4 to 2.5 | 150 `048e618d1656` |
| exponential | 2400 | 2.16 | 2.13 to 2.18 | 151 `82c5e6ab2d95` |
| exponential | 3200 | 2.27 | 2.24 to 2.31 | 151 `82c5e6ab2d95` |
| exponential | 4800 | 2.52 | 2.46 to 2.59 | 151 `82c5e6ab2d95` |
| exponential_area | 2400 | 2.39 | 2.33 to 2.45 | 152 `2425c1b677f7` |
| exponential_area | 3200 | 2.89 | 2.76 to 3.02 | 152 `2425c1b677f7` |
| exponential_area | 4800 | 4.95 | 4.46 to 5.49 | 152 `2425c1b677f7` |
| constant | 2400 | 1.9 | 1.9 to 1.91 | 153 `f69e4ce9ae5b` |
| constant | 3200 | 1.9 | 1.9 to 1.91 | 153 `f69e4ce9ae5b` |
| constant | 4800 | 1.9 | 1.9 to 1.91 | 153 `f69e4ce9ae5b` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.98 | 0.012 | 0 |  |
| 3200 | 100 | 1.98 | 0.0102 | 0 |  |
| 4800 | 100 | 1.98 | 0.00773 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.84 | 3 of 3 |
| relaxation | rejected | 0.0033 | 0 of 3 |
| logistic | rejected | 0.002 | 0 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| power | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(3, 792)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | c = 2 ± 0.0063, a = -4.127 ± 1, b = -0.6641 ± 0.058 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2 ± 0.0063, a = -4.127 ± 1, b = -0.6641 ± 0.058 | yes |
| relaxation | 18 | c = 1.974 ± 0.0025, a = -0.2307 ± 0.0096, tau = 258.4 ± 18 | yes |
| logistic | 20 | c = 1.974 ± 0.0025, k = 0.004076 ± 0.00028, x0 = -502.9 ± 44 | yes |
| logarithmic | 160 | a = 0.04321 ± 0.0012, b = 1.645 ± 0.008 | yes |
| power | 170 | a = 1.666 ± 0.007, b = 0.02222 ± 0.00064 | yes |
| linear | 680 | a = 2.77e-05 ± 1.1e-06, b = 1.888 ± 0.002 | yes |
| exponential | 690 | a = 1.889 ± 0.002, b = 1.404e-05 ± 5.4e-07 | yes |
| exponential_area | 960 | a = 1.906 ± 0.0017, b = 2.364e-09 ± 1.1e-10 | yes |
| constant | 1400 | a = 1.923 ± 0.0015 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | found | yes |
| without the 2 smallest | shifted_power | found | yes |
| without 100 | shifted_power | found | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | found | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 156 `09392b67e903`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
