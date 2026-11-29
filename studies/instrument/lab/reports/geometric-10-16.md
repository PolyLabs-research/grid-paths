# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 1.974 ± 0.015, a = -12.19 ± 6.7, b = -0.8612 ± 0.13.
- Refitted to every measured setting: c = 1.992 ± 0.0071, a = -7.413 ± 2, b = -0.7392 ± 0.06.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.68.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-10`, ledger entry 16 `13d9aff86ed0` |
| Asked | 2026-11-29T17:05:03+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-10.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-10-16.jsonl` |
| Questions in this ledger | 2 (this was number 2); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.74 | 0.127 | 0 |  |
| 150 | 100 | 1.83 | 0.104 | 0 |  |
| 200 | 100 | 1.84 | 0.0798 | 0 |  |
| 300 | 100 | 1.89 | 0.0628 | 0 |  |
| 400 | 100 | 1.9 | 0.0531 | 0 |  |
| 600 | 100 | 1.93 | 0.0405 | 0 |  |
| 800 | 100 | 1.94 | 0.0309 | 0 |  |
| 1200 | 100 | 1.95 | 0.0213 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9824).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 1.974 ± 0.015, a = -12.19 ± 6.7, b = -0.8612 ± 0.13 | 0.9824 | yes |
| relaxation | 12 | c = 1.937 ± 0.005, a = -0.3638 ± 0.029, tau = 150 ± 15 | 0.9634 | yes |
| logistic | 13 | c = 1.937 ± 0.0049, k = 0.007108 ± 0.00072, x0 = -216 ± 33 | 0.9612 | yes |
| logarithmic | 47 | a = 0.08012 ± 0.0033, b = 1.406 ± 0.019 | 0.9053 | yes |
| power | 52 | a = 1.462 ± 0.015, b = 0.0424 ± 0.0018 | 0.8974 | yes |
| linear | 200 | a = 0.0001583 ± 7.7e-06, b = 1.8 ± 0.0044 | 0.6694 | yes |
| exponential | 200 | a = 1.803 ± 0.0043, b = 8.216e-05 ± 4e-06 | 0.6595 | yes |
| exponential_area | 330 | a = 1.84 ± 0.0033, b = 5.255e-08 ± 3.1e-09 | 0.4551 | yes |
| constant | 620 | a = 1.874 ± 0.0027 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, the furthest from anything fitted (shifted_power is the only law in play).

### Predictions, recorded before the run (entry 29) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.96 | 1.94 to 1.98 | 20 `f004ea0946c9` |
| shifted_power | 3200 | 1.96 | 1.94 to 1.98 | 20 `f004ea0946c9` |
| shifted_power | 4800 | 1.97 | 1.95 to 1.99 | 20 `f004ea0946c9` |
| relaxation | 2400 | 1.94 | 1.93 to 1.95 | 21 `51d44309892d` |
| relaxation | 3200 | 1.94 | 1.93 to 1.95 | 21 `51d44309892d` |
| relaxation | 4800 | 1.94 | 1.93 to 1.95 | 21 `51d44309892d` |
| logistic | 2400 | 1.94 | 1.93 to 1.95 | 22 `9671f463dc4f` |
| logistic | 3200 | 1.94 | 1.93 to 1.95 | 22 `9671f463dc4f` |
| logistic | 4800 | 1.94 | 1.93 to 1.95 | 22 `9671f463dc4f` |
| logarithmic | 2400 | 2.03 | 2.02 to 2.04 | 23 `06f45d81dc24` |
| logarithmic | 3200 | 2.05 | 2.04 to 2.07 | 23 `06f45d81dc24` |
| logarithmic | 4800 | 2.09 | 2.07 to 2.1 | 23 `06f45d81dc24` |
| power | 2400 | 2.03 | 2.02 to 2.05 | 24 `18e674f19ca6` |
| power | 3200 | 2.06 | 2.04 to 2.08 | 24 `18e674f19ca6` |
| power | 4800 | 2.09 | 2.07 to 2.11 | 24 `18e674f19ca6` |
| linear | 2400 | 2.18 | 2.15 to 2.21 | 25 `1133c81d80ad` |
| linear | 3200 | 2.31 | 2.27 to 2.35 | 25 `1133c81d80ad` |
| linear | 4800 | 2.56 | 2.49 to 2.63 | 25 `1133c81d80ad` |
| exponential | 2400 | 2.2 | 2.16 to 2.23 | 26 `0780bb916f86` |
| exponential | 3200 | 2.35 | 2.29 to 2.4 | 26 `0780bb916f86` |
| exponential | 4800 | 2.67 | 2.58 to 2.77 | 26 `0780bb916f86` |
| exponential_area | 2400 | 2.49 | 2.41 to 2.57 | 27 `9c0d32fce5c8` |
| exponential_area | 3200 | 3.15 | 2.97 to 3.35 | 27 `9c0d32fce5c8` |
| exponential_area | 4800 | 6.18 | 5.38 to 7.09 | 27 `9c0d32fce5c8` |
| constant | 2400 | 1.87 | 1.87 to 1.88 | 28 `6b0e60d4851b` |
| constant | 3200 | 1.87 | 1.87 to 1.88 | 28 `6b0e60d4851b` |
| constant | 4800 | 1.87 | 1.87 to 1.88 | 28 `6b0e60d4851b` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.0171 | 0 |  |
| 3200 | 100 | 1.97 | 0.0127 | 0 |  |
| 4800 | 100 | 1.98 | 0.00998 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.68 | 3 of 3 |
| relaxation | rejected | 7e-07 | 0 of 3 |
| logistic | rejected | 3.1e-07 | 0 of 3 |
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
| shifted_power | 0 | c = 1.992 ± 0.0071, a = -7.413 ± 2, b = -0.7392 ± 0.06 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 1.992 ± 0.0071, a = -7.413 ± 2, b = -0.7392 ± 0.06 | yes |
| relaxation | 49 | c = 1.963 ± 0.0032, a = -0.3123 ± 0.014, tau = 230.5 ± 16 | yes |
| logistic | 53 | c = 1.963 ± 0.0032, k = 0.004635 ± 0.00033, x0 = -368.7 ± 35 | yes |
| logarithmic | 170 | a = 0.05595 ± 0.0016, b = 1.541 ± 0.011 | yes |
| power | 190 | a = 1.576 ± 0.0088, b = 0.02901 ± 0.00085 | yes |
| linear | 670 | a = 3.616e-05 ± 1.4e-06, b = 1.855 ± 0.0026 | yes |
| exponential | 680 | a = 1.856 ± 0.0026, b = 1.841e-05 ± 7.1e-07 | yes |
| exponential_area | 930 | a = 1.879 ± 0.0022, b = 3.116e-09 ± 1.5e-10 | yes |
| constant | 1300 | a = 1.901 ± 0.002 | yes |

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

Verdict entry 31 `3d262a60ca55`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
