# How does reading depend on side of the grid?

**Verdict: fragile** (leading: shifted_power)

shifted_power passed, but the verdict flips without the 1 smallest (relaxation); without the 2 smallest (relaxation); without 100 (relaxation).

| | |
| --- | --- |
| Question | `gamma-00`, ledger entry 0 `0733a0b6a26e` |
| Asked | 2026-11-29T17:30:50+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/questions/gamma-00.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `bf2b09ee79`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-00-0.jsonl` |
| Questions in this ledger | 15 (this was number 1); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,200 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.87 | 0.115 | 0 |  |
| 150 | 100 | 1.93 | 0.0978 | 0 |  |
| 200 | 100 | 1.95 | 0.0873 | 0 |  |
| 300 | 100 | 1.96 | 0.0733 | 0 |  |
| 400 | 100 | 2 | 0.0516 | 0 |  |
| 600 | 100 | 2.03 | 0.0399 | 0 |  |
| 800 | 100 | 2.04 | 0.0349 | 0 |  |
| 1200 | 100 | 2.06 | 0.0238 | 0 |  |

## Round 1: fragile

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9870).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -1.755 ± 0.63, b = -0.3706 ± 0.12, c = 2.189 ± 0.068 | 0.987 | yes |
| relaxation | 5.1 | a = -0.2626 ± 0.014, c = 2.059 ± 0.0072, tau = 264.5 ± 32 | 0.9781 | yes |
| logistic | 5.7 | c = 2.058 ± 0.007, k = 0.004012 ± 0.00048, x0 = -487.1 ± 68 | 0.9771 | yes |
| logarithmic | 7.5 | a = 0.07706 ± 0.0033, b = 1.529 ± 0.019 | 0.9703 | yes |
| power | 9.7 | a = 1.577 ± 0.015, b = 0.03881 ± 0.0016 | 0.9666 | yes |
| linear | 110 | a = 0.0001598 ± 7.5e-06, b = 1.904 ± 0.0043 | 0.7892 | yes |
| exponential | 120 | a = 1.907 ± 0.0042, b = 7.88e-05 ± 3.7e-06 | 0.78 | yes |
| exponential_area | 240 | a = 1.943 ± 0.0032, b = 5.179e-08 ± 2.9e-09 | 0.5682 | yes |
| constant | 560 | a = 1.978 ± 0.0026 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic, logarithmic, power disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 19 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 13) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 2.09 | 2.07 to 2.11 | 4 `c0796b14fcad` |
| shifted_power | 3200 | 2.1 | 2.07 to 2.13 | 4 `c0796b14fcad` |
| shifted_power | 4800 | 2.11 | 2.08 to 2.15 | 4 `c0796b14fcad` |
| relaxation | 2400 | 2.06 | 2.05 to 2.07 | 5 `4ee7751e0ef6` |
| relaxation | 3200 | 2.06 | 2.04 to 2.07 | 5 `4ee7751e0ef6` |
| relaxation | 4800 | 2.06 | 2.04 to 2.07 | 5 `4ee7751e0ef6` |
| logistic | 2400 | 2.06 | 2.04 to 2.07 | 6 `a86f10dd4b13` |
| logistic | 3200 | 2.06 | 2.04 to 2.07 | 6 `a86f10dd4b13` |
| logistic | 4800 | 2.06 | 2.04 to 2.07 | 6 `a86f10dd4b13` |
| logarithmic | 2400 | 2.13 | 2.11 to 2.14 | 7 `e4dc7f73d799` |
| logarithmic | 3200 | 2.15 | 2.14 to 2.17 | 7 `e4dc7f73d799` |
| logarithmic | 4800 | 2.18 | 2.16 to 2.2 | 7 `e4dc7f73d799` |
| power | 2400 | 2.13 | 2.12 to 2.15 | 8 `bbf4c990d7c1` |
| power | 3200 | 2.16 | 2.14 to 2.17 | 8 `bbf4c990d7c1` |
| power | 4800 | 2.19 | 2.17 to 2.21 | 8 `bbf4c990d7c1` |
| linear | 2400 | 2.29 | 2.26 to 2.32 | 9 `8ef0bdd82cc9` |
| linear | 3200 | 2.42 | 2.37 to 2.46 | 9 `8ef0bdd82cc9` |
| linear | 4800 | 2.67 | 2.61 to 2.74 | 9 `8ef0bdd82cc9` |
| exponential | 2400 | 2.3 | 2.27 to 2.34 | 10 `747c23ea2771` |
| exponential | 3200 | 2.45 | 2.4 to 2.5 | 10 `747c23ea2771` |
| exponential | 4800 | 2.78 | 2.7 to 2.87 | 10 `747c23ea2771` |
| exponential_area | 2400 | 2.62 | 2.54 to 2.7 | 11 `c1b83a50ccf5` |
| exponential_area | 3200 | 3.3 | 3.12 to 3.49 | 11 `c1b83a50ccf5` |
| exponential_area | 4800 | 6.41 | 5.64 to 7.28 | 11 `c1b83a50ccf5` |
| constant | 2400 | 1.98 | 1.97 to 1.98 | 12 `453fd001de07` |
| constant | 3200 | 1.98 | 1.97 to 1.98 | 12 `453fd001de07` |
| constant | 4800 | 1.98 | 1.97 to 1.98 | 12 `453fd001de07` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 2.08 | 0.0163 | 0 |  |
| 3200 | 100 | 2.08 | 0.0156 | 0 |  |
| 4800 | 100 | 2.09 | 0.0101 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.59 | 3 of 3 |
| relaxation | consistent | 0.041 | 1 of 3 |
| logistic | consistent | 0.028 | 1 of 3 |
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
| shifted_power | 0 | a = -2.847 ± 0.64, b = -0.5213 ± 0.055, c = 2.126 ± 0.012 |
| relaxation | 13 | a = -0.2593 ± 0.0094, c = 2.078 ± 0.0035, tau = 343.4 ± 25 |
| logistic | 15 | c = 2.077 ± 0.0035, k = 0.003086 ± 0.00022, x0 = -639.4 ± 55 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -2.847 ± 0.64, b = -0.5213 ± 0.055, c = 2.126 ± 0.012 | yes |
| relaxation | 13 | a = -0.2593 ± 0.0094, c = 2.078 ± 0.0035, tau = 343.4 ± 25 | yes |
| logistic | 15 | c = 2.077 ± 0.0035, k = 0.003086 ± 0.00022, x0 = -639.4 ± 55 | yes |
| logarithmic | 100 | a = 0.05557 ± 0.0016, b = 1.648 ± 0.01 | yes |
| power | 110 | a = 1.681 ± 0.0087, b = 0.02738 ± 0.00079 | yes |
| linear | 590 | a = 3.679e-05 ± 1.4e-06, b = 1.96 ± 0.0025 | yes |
| exponential | 600 | a = 1.961 ± 0.0025, b = 1.777e-05 ± 6.6e-07 | yes |
| exponential_area | 870 | a = 1.983 ± 0.0022, b = 3.012e-09 ± 1.4e-10 | yes |
| constant | 1300 | a = 2.006 ± 0.0019 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | relaxation | inconclusive | NO |
| without the 2 smallest | relaxation | inconclusive | NO |
| without 100 | relaxation | inconclusive | NO |
| without 150 | shifted_power | inconclusive | yes |
| without 200 | shifted_power | inconclusive | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | inconclusive | yes |

Verdict entry 15 `1427adfdd988`.

## Round 2: fragile

### Fits to 11 settings (log space)

best fit by BIC: shifted_power (r2=0.9902).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -2.847 ± 0.64, b = -0.5213 ± 0.055, c = 2.126 ± 0.012 | 0.9902 | yes |
| relaxation | 13 | a = -0.2593 ± 0.0094, c = 2.078 ± 0.0035, tau = 343.4 ± 25 | 0.9805 | yes |
| logistic | 15 | c = 2.077 ± 0.0035, k = 0.003086 ± 0.00022, x0 = -639.4 ± 55 | 0.9792 | yes |
| logarithmic | 100 | a = 0.05557 ± 0.0016, b = 1.648 ± 0.01 | 0.9135 | yes |
| power | 110 | a = 1.681 ± 0.0087, b = 0.02738 ± 0.00079 | 0.9053 | yes |
| linear | 590 | a = 3.679e-05 ± 1.4e-06, b = 1.96 ± 0.0025 | 0.5515 | yes |
| exponential | 600 | a = 1.961 ± 0.0025, b = 1.777e-05 ± 6.6e-07 | 0.5436 | yes |
| exponential_area | 870 | a = 1.983 ± 0.0022, b = 3.012e-09 ± 1.4e-10 | 0.3394 | yes |
| constant | 1300 | a = 2.006 ± 0.0019 | 0 | yes |

Held-out settings chosen: side of the grid = 1600, the furthest from anything fitted (shifted_power is the only law in play).

### Predictions, recorded before the run (entry 26) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 1600 | 2.07 | 2.06 to 2.07 | 17 `cb1b96865f03` |
| relaxation | 1600 | 2.08 | 2.07 to 2.08 | 18 `d4989908b54d` |
| logistic | 1600 | 2.08 | 2.07 to 2.08 | 19 `5ef68c36932d` |
| logarithmic | 1600 | 2.06 | 2.05 to 2.06 | 20 `4b340d226fd1` |
| power | 1600 | 2.06 | 2.05 to 2.06 | 21 `d87a4805d4b6` |
| linear | 1600 | 2.02 | 2.01 to 2.02 | 22 `618de3a2955c` |
| exponential | 1600 | 2.02 | 2.01 to 2.02 | 23 `9b459a3b4aeb` |
| exponential_area | 1600 | 2 | 1.99 to 2 | 24 `1b17dc47272a` |
| constant | 1600 | 2.01 | 2 to 2.01 | 25 `81daa0ce3121` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 1600 | 100 | 2.07 | 0.0215 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.54 | 1 of 1 |
| relaxation | consistent | 0.42 | 1 of 1 |
| logistic | consistent | 0.42 | 1 of 1 |
| logarithmic | consistent | 0.11 | 1 of 1 |
| power | consistent | 0.078 | 1 of 1 |
| linear | rejected | 0 | 0 of 1 |
| exponential | rejected | 0 | 0 of 1 |
| exponential_area | rejected | 0 | 0 of 1 |
| constant | rejected | 0 | 0 of 1 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(1, 1089)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | a = -2.85 ± 0.61, b = -0.5205 ± 0.053, c = 2.127 ± 0.012 |
| relaxation | 14 | a = -0.2588 ± 0.0091, c = 2.077 ± 0.003, tau = 339.1 ± 23 |
| logistic | 16 | c = 2.076 ± 0.003, k = 0.003126 ± 0.00021, x0 = -631.7 ± 52 |
| logarithmic | 110 | a = 0.05614 ± 0.0015, b = 1.645 ± 0.0098 |
| power | 120 | a = 1.678 ± 0.0083, b = 0.02768 ± 0.00074 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -2.85 ± 0.61, b = -0.5205 ± 0.053, c = 2.127 ± 0.012 | yes |
| relaxation | 14 | a = -0.2588 ± 0.0091, c = 2.077 ± 0.003, tau = 339.1 ± 23 | yes |
| logistic | 16 | c = 2.076 ± 0.003, k = 0.003126 ± 0.00021, x0 = -631.7 ± 52 | yes |
| logarithmic | 110 | a = 0.05614 ± 0.0015, b = 1.645 ± 0.0098 | yes |
| power | 120 | a = 1.678 ± 0.0083, b = 0.02768 ± 0.00074 | yes |
| linear | 690 | a = 3.76e-05 ± 1.3e-06, b = 1.963 ± 0.0024 | yes |
| exponential | 710 | a = 1.964 ± 0.0024, b = 1.808e-05 ± 6.3e-07 | yes |
| exponential_area | 1100 | a = 1.99 ± 0.002, b = 2.935e-09 ± 1.4e-10 | yes |
| constant | 1500 | a = 2.011 ± 0.0018 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | relaxation | inconclusive | NO |
| without the 2 smallest | relaxation | inconclusive | NO |
| without 100 | relaxation | inconclusive | NO |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | inconclusive | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |
| without 2400 | shifted_power | found | yes |
| without 3200 | shifted_power | found | yes |
| without 4800 | shifted_power | inconclusive | yes |

Verdict entry 28 `1faf6a0ac8ad`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
