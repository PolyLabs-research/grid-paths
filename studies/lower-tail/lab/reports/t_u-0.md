# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 1.733 ± 0.0095, a = -2.219 ± 0.71, b = -0.6075 ± 0.082.
- Refitted to every measured setting: c = 1.728 ± 0.003, a = -2.595 ± 0.44, b = -0.6489 ± 0.039.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.95.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `t_u`, ledger entry 0 `ffc23807fb22` |
| Asked | 2026-12-05T12:36:31+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/lower-tail/lab/questions/t_u.py:run`; 200 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `53b67508a9` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/t_u-0.jsonl` |
| Questions in this ledger | 1 (this was number 1); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 2,200 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 200 | 1.6 | 0.0621 | 0 |  |
| 150 | 200 | 1.63 | 0.048 | 0 |  |
| 200 | 200 | 1.64 | 0.0413 | 0 |  |
| 300 | 200 | 1.66 | 0.0348 | 0 |  |
| 400 | 200 | 1.68 | 0.0278 | 0 |  |
| 600 | 200 | 1.69 | 0.0213 | 0 |  |
| 800 | 200 | 1.69 | 0.0162 | 0 |  |
| 1200 | 200 | 1.7 | 0.0126 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9987).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 1.733 ± 0.0095, a = -2.219 ± 0.71, b = -0.6075 ± 0.082 | 0.9987 | yes |
| relaxation | 9.1 | c = 1.698 ± 0.002, a = -0.164 ± 0.0074, tau = 190.6 ± 14 | 0.992 | yes |
| logistic | 10 | c = 1.697 ± 0.0019, k = 0.00546 ± 0.00039, x0 = -414.3 ± 37 | 0.9913 | yes |
| logarithmic | 59 | a = 0.04175 ± 0.0012, b = 1.417 ± 0.0068 | 0.9538 | yes |
| power | 64 | a = 1.435 ± 0.0059, b = 0.02504 ± 0.0007 | 0.95 | yes |
| linear | 360 | a = 8.351e-05 ± 2.7e-06, b = 1.622 ± 0.0015 | 0.7318 | yes |
| exponential | 370 | a = 1.623 ± 0.0015, b = 4.947e-05 ± 1.6e-06 | 0.7257 | yes |
| exponential_area | 650 | a = 1.643 ± 0.0012, b = 3.199e-08 ± 1.2e-09 | 0.5118 | yes |
| constant | 1300 | a = 1.661 ± 0.00093 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 37 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 13) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.71 | 1.71 to 1.72 | 4 `62ca39b4ed31` |
| shifted_power | 3200 | 1.72 | 1.71 to 1.72 | 4 `62ca39b4ed31` |
| shifted_power | 4800 | 1.72 | 1.71 to 1.73 | 4 `62ca39b4ed31` |
| relaxation | 2400 | 1.7 | 1.69 to 1.7 | 5 `cbd29949eb18` |
| relaxation | 3200 | 1.7 | 1.69 to 1.7 | 5 `cbd29949eb18` |
| relaxation | 4800 | 1.7 | 1.69 to 1.7 | 5 `cbd29949eb18` |
| logistic | 2400 | 1.7 | 1.69 to 1.7 | 6 `ed3f277fac08` |
| logistic | 3200 | 1.7 | 1.69 to 1.7 | 6 `ed3f277fac08` |
| logistic | 4800 | 1.7 | 1.69 to 1.7 | 6 `ed3f277fac08` |
| logarithmic | 2400 | 1.74 | 1.74 to 1.75 | 7 `acca27ecbc25` |
| logarithmic | 3200 | 1.75 | 1.75 to 1.76 | 7 `acca27ecbc25` |
| logarithmic | 4800 | 1.77 | 1.76 to 1.78 | 7 `acca27ecbc25` |
| power | 2400 | 1.74 | 1.74 to 1.75 | 8 `f324992be5f8` |
| power | 3200 | 1.76 | 1.75 to 1.76 | 8 `f324992be5f8` |
| power | 4800 | 1.77 | 1.77 to 1.78 | 8 `f324992be5f8` |
| linear | 2400 | 1.82 | 1.81 to 1.83 | 9 `88ba00536015` |
| linear | 3200 | 1.89 | 1.87 to 1.9 | 9 `88ba00536015` |
| linear | 4800 | 2.02 | 2 to 2.05 | 9 `88ba00536015` |
| exponential | 2400 | 1.83 | 1.82 to 1.84 | 10 `160a413ad43a` |
| exponential | 3200 | 1.9 | 1.88 to 1.92 | 10 `160a413ad43a` |
| exponential | 4800 | 2.06 | 2.03 to 2.09 | 10 `160a413ad43a` |
| exponential_area | 2400 | 1.97 | 1.95 to 2 | 11 `4a259254171f` |
| exponential_area | 3200 | 2.28 | 2.23 to 2.33 | 11 `4a259254171f` |
| exponential_area | 4800 | 3.43 | 3.25 to 3.62 | 11 `4a259254171f` |
| constant | 2400 | 1.66 | 1.66 to 1.66 | 12 `1b15110af408` |
| constant | 3200 | 1.66 | 1.66 to 1.66 | 12 `1b15110af408` |
| constant | 4800 | 1.66 | 1.66 to 1.66 | 12 `1b15110af408` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 200 | 1.71 | 0.00765 | 0 |  |
| 3200 | 200 | 1.71 | 0.0064 | 0 |  |
| 4800 | 200 | 1.72 | 0.00508 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.95 | 3 of 3 |
| relaxation | rejected | 6.3e-09 | 0 of 3 |
| logistic | rejected | 2.3e-09 | 0 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| power | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(3, 1592)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | c = 1.728 ± 0.003, a = -2.595 ± 0.44, b = -0.6489 ± 0.039 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 1.728 ± 0.003, a = -2.595 ± 0.44, b = -0.6489 ± 0.039 | yes |
| relaxation | 58 | c = 1.709 ± 0.0011, a = -0.1524 ± 0.0043, tau = 265.9 ± 13 | yes |
| logistic | 62 | c = 1.709 ± 0.0011, k = 0.003914 ± 0.00018, x0 = -598.7 ± 34 | yes |
| logarithmic | 330 | a = 0.02901 ± 0.00056, b = 1.488 ± 0.0037 | yes |
| power | 350 | a = 1.499 ± 0.0033, b = 0.01718 ± 0.00033 | yes |
| linear | 1400 | a = 1.872e-05 ± 4.8e-07, b = 1.651 ± 0.00091 | yes |
| exponential | 1500 | a = 1.652 ± 0.0009, b = 1.096e-05 ± 2.8e-07 | yes |
| exponential_area | 2000 | a = 1.663 ± 0.00078, b = 1.853e-09 ± 6e-11 | yes |
| constant | 3000 | a = 1.675 ± 0.00069 | yes |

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

Verdict entry 15 `49f2fbd4f4b2`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
