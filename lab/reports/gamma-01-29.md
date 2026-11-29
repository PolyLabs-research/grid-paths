# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): a = -2.665 ± 1.3, b = -0.5146 ± 0.13, c = 2.109 ± 0.037.
- Refitted to every measured setting: a = -3.456 ± 0.9, b = -0.5868 ± 0.062, c = 2.09 ± 0.01.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.94.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `gamma-01`, ledger entry 29 `0b3beaeb051c` |
| Asked | 2026-11-29T17:35:43+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/questions/gamma-01.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `bf2b09ee79`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-01-29.jsonl` |
| Questions in this ledger | 15 (this was number 2); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.87 | 0.117 | 0 |  |
| 150 | 100 | 1.89 | 0.105 | 0 |  |
| 200 | 100 | 1.95 | 0.0919 | 0 |  |
| 300 | 100 | 1.97 | 0.0572 | 0 |  |
| 400 | 100 | 1.99 | 0.0559 | 0 |  |
| 600 | 100 | 2.01 | 0.0408 | 0 |  |
| 800 | 100 | 2.02 | 0.0324 | 0 |  |
| 1200 | 100 | 2.04 | 0.027 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9845).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -2.665 ± 1.3, b = -0.5146 ± 0.13, c = 2.109 ± 0.037 | 0.9845 | yes |
| relaxation | 3 | a = -0.27 ± 0.019, c = 2.031 ± 0.006, tau = 205.6 ± 25 | 0.9784 | yes |
| logistic | 3.5 | c = 2.03 ± 0.0058, k = 0.005167 ± 0.00062, x0 = -369.7 ± 57 | 0.9773 | yes |
| logarithmic | 14 | a = 0.07182 ± 0.0033, b = 1.546 ± 0.019 | 0.9517 | yes |
| power | 16 | a = 1.589 ± 0.016, b = 0.03637 ± 0.0017 | 0.9469 | yes |
| linear | 120 | a = 0.0001459 ± 7.7e-06, b = 1.898 ± 0.0044 | 0.7456 | yes |
| exponential | 120 | a = 1.9 ± 0.0042, b = 7.253e-05 ± 3.8e-06 | 0.737 | yes |
| exponential_area | 220 | a = 1.934 ± 0.0033, b = 4.726e-08 ± 2.9e-09 | 0.5279 | yes |
| constant | 480 | a = 1.965 ± 0.0027 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 14 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 42) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 2.06 | 2.04 to 2.08 | 33 `84ccbeb0fd30` |
| shifted_power | 3200 | 2.07 | 2.04 to 2.09 | 33 `84ccbeb0fd30` |
| shifted_power | 4800 | 2.08 | 2.05 to 2.11 | 33 `84ccbeb0fd30` |
| relaxation | 2400 | 2.03 | 2.02 to 2.04 | 34 `78b99566c3f3` |
| relaxation | 3200 | 2.03 | 2.02 to 2.04 | 34 `78b99566c3f3` |
| relaxation | 4800 | 2.03 | 2.02 to 2.04 | 34 `78b99566c3f3` |
| logistic | 2400 | 2.03 | 2.02 to 2.04 | 35 `4b086b1e2db7` |
| logistic | 3200 | 2.03 | 2.02 to 2.04 | 35 `4b086b1e2db7` |
| logistic | 4800 | 2.03 | 2.02 to 2.04 | 35 `4b086b1e2db7` |
| logarithmic | 2400 | 2.11 | 2.09 to 2.12 | 36 `e983db65a414` |
| logarithmic | 3200 | 2.13 | 2.11 to 2.14 | 36 `e983db65a414` |
| logarithmic | 4800 | 2.15 | 2.14 to 2.17 | 36 `e983db65a414` |
| power | 2400 | 2.11 | 2.09 to 2.12 | 37 `bc7203115170` |
| power | 3200 | 2.13 | 2.11 to 2.15 | 37 `bc7203115170` |
| power | 4800 | 2.16 | 2.14 to 2.18 | 37 `bc7203115170` |
| linear | 2400 | 2.25 | 2.22 to 2.28 | 38 `177628f2ca49` |
| linear | 3200 | 2.36 | 2.32 to 2.41 | 38 `177628f2ca49` |
| linear | 4800 | 2.6 | 2.53 to 2.66 | 38 `177628f2ca49` |
| exponential | 2400 | 2.26 | 2.23 to 2.29 | 39 `8f69beb20797` |
| exponential | 3200 | 2.4 | 2.35 to 2.45 | 39 `8f69beb20797` |
| exponential | 4800 | 2.69 | 2.6 to 2.78 | 39 `8f69beb20797` |
| exponential_area | 2400 | 2.54 | 2.46 to 2.62 | 40 `145556638bd0` |
| exponential_area | 3200 | 3.14 | 2.96 to 3.32 | 40 `145556638bd0` |
| exponential_area | 4800 | 5.74 | 5.04 to 6.55 | 40 `145556638bd0` |
| constant | 2400 | 1.97 | 1.96 to 1.97 | 41 `61e3a447524c` |
| constant | 3200 | 1.97 | 1.96 to 1.97 | 41 `61e3a447524c` |
| constant | 4800 | 1.97 | 1.96 to 1.97 | 41 `61e3a447524c` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 2.05 | 0.0149 | 0 |  |
| 3200 | 100 | 2.06 | 0.0127 | 0 |  |
| 4800 | 100 | 2.06 | 0.00995 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.94 | 3 of 3 |
| relaxation | rejected | 0.002 | 0 of 3 |
| logistic | rejected | 0.0011 | 0 of 3 |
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
| shifted_power | 0 | a = -3.456 ± 0.9, b = -0.5868 ± 0.062, c = 2.09 ± 0.01 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -3.456 ± 0.9, b = -0.5868 ± 0.062, c = 2.09 ± 0.01 | yes |
| relaxation | 19 | a = -0.2537 ± 0.011, c = 2.053 ± 0.0034, tau = 293.5 ± 23 | yes |
| logistic | 21 | c = 2.052 ± 0.0034, k = 0.003608 ± 0.00028, x0 = -550.6 ± 53 | yes |
| logarithmic | 100 | a = 0.051 ± 0.0016, b = 1.662 ± 0.01 | yes |
| power | 110 | a = 1.69 ± 0.0089, b = 0.02533 ± 0.0008 | yes |
| linear | 510 | a = 3.338e-05 ± 1.4e-06, b = 1.948 ± 0.0026 | yes |
| exponential | 520 | a = 1.949 ± 0.0026, b = 1.629e-05 ± 6.7e-07 | yes |
| exponential_area | 740 | a = 1.97 ± 0.0022, b = 2.758e-09 ± 1.4e-10 | yes |
| constant | 1100 | a = 1.991 ± 0.002 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | found | yes |
| without the 2 smallest | shifted_power | inconclusive | yes |
| without 100 | shifted_power | found | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | inconclusive | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 44 `bb411961aa83`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
