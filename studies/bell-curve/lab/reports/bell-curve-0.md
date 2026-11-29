# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 1.741 ± 0.011, a = -3.097 ± 1.4, b = -0.6831 ± 0.11.
- Refitted to every measured setting: c = 1.74 ± 0.0037, a = -3.267 ± 0.78, b = -0.6968 ± 0.054.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.99.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `bell-curve`, ledger entry 0 `93707720329d` |
| Asked | 2026-11-29T18:32:30+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/bell-curve/lab/questions/bell-curve.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `29346e6aa9` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/bell-curve-0.jsonl` |
| Questions in this ledger | 1 (this was number 1); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.61 | 0.0612 | 0 |  |
| 150 | 100 | 1.64 | 0.0514 | 0 |  |
| 200 | 100 | 1.66 | 0.0427 | 0 |  |
| 300 | 100 | 1.68 | 0.0275 | 0 |  |
| 400 | 100 | 1.69 | 0.0251 | 0 |  |
| 600 | 100 | 1.7 | 0.0188 | 0 |  |
| 800 | 100 | 1.71 | 0.0169 | 0 |  |
| 1200 | 100 | 1.72 | 0.0125 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9978).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 1.741 ± 0.011, a = -3.097 ± 1.4, b = -0.6831 ± 0.11 | 0.9978 | yes |
| relaxation | 8.6 | c = 1.712 ± 0.0027, a = -0.1737 ± 0.011, tau = 181.2 ± 18 | 0.9863 | yes |
| logistic | 9.3 | c = 1.712 ± 0.0026, k = 0.005734 ± 0.00055, x0 = -385.7 ± 47 | 0.9853 | yes |
| logarithmic | 38 | a = 0.04296 ± 0.0016, b = 1.424 ± 0.0095 | 0.9432 | yes |
| power | 42 | a = 1.443 ± 0.0082, b = 0.02554 ± 0.00097 | 0.939 | yes |
| linear | 210 | a = 8.533e-05 ± 3.7e-06, b = 1.635 ± 0.0021 | 0.7133 | yes |
| exponential | 210 | a = 1.636 ± 0.0021, b = 5.009e-05 ± 2.2e-06 | 0.707 | yes |
| exponential_area | 370 | a = 1.657 ± 0.0016, b = 3.214e-08 ± 1.7e-09 | 0.491 | yes |
| constant | 740 | a = 1.675 ± 0.0013 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 19 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 13) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.73 | 1.72 to 1.74 | 4 `e326b82d9ebd` |
| shifted_power | 3200 | 1.73 | 1.72 to 1.74 | 4 `e326b82d9ebd` |
| shifted_power | 4800 | 1.73 | 1.72 to 1.74 | 4 `e326b82d9ebd` |
| relaxation | 2400 | 1.71 | 1.71 to 1.72 | 5 `f829b0a22b84` |
| relaxation | 3200 | 1.71 | 1.71 to 1.72 | 5 `f829b0a22b84` |
| relaxation | 4800 | 1.71 | 1.71 to 1.72 | 5 `f829b0a22b84` |
| logistic | 2400 | 1.71 | 1.71 to 1.72 | 6 `cf6096aaef81` |
| logistic | 3200 | 1.71 | 1.71 to 1.72 | 6 `cf6096aaef81` |
| logistic | 4800 | 1.71 | 1.71 to 1.72 | 6 `cf6096aaef81` |
| logarithmic | 2400 | 1.76 | 1.75 to 1.77 | 7 `5adaa6be4df1` |
| logarithmic | 3200 | 1.77 | 1.76 to 1.78 | 7 `5adaa6be4df1` |
| logarithmic | 4800 | 1.79 | 1.78 to 1.8 | 7 `5adaa6be4df1` |
| power | 2400 | 1.76 | 1.75 to 1.77 | 8 `2f106fa305e3` |
| power | 3200 | 1.77 | 1.77 to 1.78 | 8 `2f106fa305e3` |
| power | 4800 | 1.79 | 1.78 to 1.8 | 8 `2f106fa305e3` |
| linear | 2400 | 1.84 | 1.83 to 1.85 | 9 `d793a7ca0263` |
| linear | 3200 | 1.91 | 1.89 to 1.93 | 9 `d793a7ca0263` |
| linear | 4800 | 2.04 | 2.01 to 2.08 | 9 `d793a7ca0263` |
| exponential | 2400 | 1.85 | 1.83 to 1.86 | 10 `c356668dc674` |
| exponential | 3200 | 1.92 | 1.9 to 1.94 | 10 `c356668dc674` |
| exponential | 4800 | 2.08 | 2.04 to 2.12 | 10 `c356668dc674` |
| exponential_area | 2400 | 1.99 | 1.96 to 2.03 | 11 `745a887c47a8` |
| exponential_area | 3200 | 2.3 | 2.23 to 2.38 | 11 `745a887c47a8` |
| exponential_area | 4800 | 3.47 | 3.22 to 3.74 | 11 `745a887c47a8` |
| constant | 2400 | 1.68 | 1.67 to 1.68 | 12 `56e8ea34b6ff` |
| constant | 3200 | 1.68 | 1.67 to 1.68 | 12 `56e8ea34b6ff` |
| constant | 4800 | 1.68 | 1.67 to 1.68 | 12 `56e8ea34b6ff` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.73 | 0.00707 | 0 |  |
| 3200 | 100 | 1.73 | 0.00619 | 0 |  |
| 4800 | 100 | 1.73 | 0.00506 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.99 | 3 of 3 |
| relaxation | rejected | 6.4e-05 | 0 of 3 |
| logistic | rejected | 4e-05 | 0 of 3 |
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
| shifted_power | 0 | c = 1.74 ± 0.0037, a = -3.267 ± 0.78, b = -0.6968 ± 0.054 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 1.74 ± 0.0037, a = -3.267 ± 0.78, b = -0.6968 ± 0.054 | yes |
| relaxation | 36 | c = 1.724 ± 0.0016, a = -0.1598 ± 0.0063, tau = 251.2 ± 16 | yes |
| logistic | 38 | c = 1.723 ± 0.0016, k = 0.004138 ± 0.00027, x0 = -556.6 ± 44 | yes |
| logarithmic | 200 | a = 0.02948 ± 0.00078, b = 1.499 ± 0.0051 | yes |
| power | 210 | a = 1.511 ± 0.0046, b = 0.0173 ± 0.00046 | yes |
| linear | 800 | a = 1.887e-05 ± 6.7e-07, b = 1.665 ± 0.0013 | yes |
| exponential | 810 | a = 1.666 ± 0.0013, b = 1.095e-05 ± 3.9e-07 | yes |
| exponential_area | 1100 | a = 1.678 ± 0.0011, b = 1.846e-09 ± 8.3e-11 | yes |
| constant | 1600 | a = 1.689 ± 0.00096 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | found | yes |
| without the 2 smallest | shifted_power | inconclusive | yes |
| without 100 | shifted_power | found | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | found | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 15 `7a5a4ebe586e`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
