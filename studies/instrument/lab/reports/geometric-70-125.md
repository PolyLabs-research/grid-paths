# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.017 ± 0.028, a = -2.436 ± 1.2, b = -0.5338 ± 0.13.
- Refitted to every measured setting: c = 2.006 ± 0.0083, a = -2.915 ± 0.73, b = -0.5834 ± 0.059.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.97.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-70`, ledger entry 125 `a8da5b9263e8` |
| Asked | 2026-11-29T17:20:23+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-70.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-70-125.jsonl` |
| Questions in this ledger | 8 (this was number 8); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.81 | 0.111 | 0 |  |
| 150 | 100 | 1.84 | 0.0771 | 0 |  |
| 200 | 100 | 1.88 | 0.0686 | 0 |  |
| 300 | 100 | 1.91 | 0.0501 | 0 |  |
| 400 | 100 | 1.92 | 0.0398 | 0 |  |
| 600 | 100 | 1.94 | 0.0282 | 0 |  |
| 800 | 100 | 1.95 | 0.0222 | 0 |  |
| 1200 | 100 | 1.96 | 0.021 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9957).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.017 ± 0.028, a = -2.436 ± 1.2, b = -0.5338 ± 0.13 | 0.9957 | yes |
| relaxation | 3.5 | c = 1.954 ± 0.0048, a = -0.2312 ± 0.016, tau = 203.3 ± 24 | 0.9891 | yes |
| logistic | 4 | c = 1.954 ± 0.0047, k = 0.005184 ± 0.0006, x0 = -393.5 ± 57 | 0.9882 | yes |
| logarithmic | 16 | a = 0.06106 ± 0.0027, b = 1.542 ± 0.016 | 0.9604 | yes |
| power | 19 | a = 1.574 ± 0.013, b = 0.03202 ± 0.0014 | 0.9561 | yes |
| linear | 130 | a = 0.0001236 ± 6.3e-06, b = 1.841 ± 0.0036 | 0.7498 | yes |
| exponential | 130 | a = 1.843 ± 0.0035, b = 6.377e-05 ± 3.2e-06 | 0.7422 | yes |
| exponential_area | 240 | a = 1.872 ± 0.0027, b = 4.152e-08 ± 2.5e-09 | 0.5306 | yes |
| constant | 520 | a = 1.899 ± 0.0022 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 15 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 138) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.96 to 2 | 129 `f4d268e0c18f` |
| shifted_power | 3200 | 1.98 | 1.96 to 2 | 129 `f4d268e0c18f` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.01 | 129 `f4d268e0c18f` |
| relaxation | 2400 | 1.95 | 1.94 to 1.96 | 130 `a74aadebfc8d` |
| relaxation | 3200 | 1.95 | 1.94 to 1.96 | 130 `a74aadebfc8d` |
| relaxation | 4800 | 1.95 | 1.94 to 1.96 | 130 `a74aadebfc8d` |
| logistic | 2400 | 1.95 | 1.94 to 1.96 | 131 `f4cc46ceb39d` |
| logistic | 3200 | 1.95 | 1.94 to 1.96 | 131 `f4cc46ceb39d` |
| logistic | 4800 | 1.95 | 1.94 to 1.96 | 131 `f4cc46ceb39d` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.03 | 132 `3bca1bc68e55` |
| logarithmic | 3200 | 2.04 | 2.02 to 2.05 | 132 `3bca1bc68e55` |
| logarithmic | 4800 | 2.06 | 2.05 to 2.07 | 132 `3bca1bc68e55` |
| power | 2400 | 2.02 | 2.01 to 2.03 | 133 `eecde821ddd6` |
| power | 3200 | 2.04 | 2.03 to 2.05 | 133 `eecde821ddd6` |
| power | 4800 | 2.07 | 2.05 to 2.08 | 133 `eecde821ddd6` |
| linear | 2400 | 2.14 | 2.11 to 2.16 | 134 `faf1ca78fd76` |
| linear | 3200 | 2.24 | 2.2 to 2.27 | 134 `faf1ca78fd76` |
| linear | 4800 | 2.43 | 2.38 to 2.49 | 134 `faf1ca78fd76` |
| exponential | 2400 | 2.15 | 2.12 to 2.17 | 135 `4be2e019ca22` |
| exponential | 3200 | 2.26 | 2.22 to 2.3 | 135 `4be2e019ca22` |
| exponential | 4800 | 2.5 | 2.43 to 2.57 | 135 `4be2e019ca22` |
| exponential_area | 2400 | 2.38 | 2.32 to 2.44 | 136 `ed0f4364ce2c` |
| exponential_area | 3200 | 2.86 | 2.73 to 3 | 136 `ed0f4364ce2c` |
| exponential_area | 4800 | 4.87 | 4.36 to 5.44 | 136 `ed0f4364ce2c` |
| constant | 2400 | 1.9 | 1.89 to 1.9 | 137 `26586a635130` |
| constant | 3200 | 1.9 | 1.89 to 1.9 | 137 `26586a635130` |
| constant | 4800 | 1.9 | 1.89 to 1.9 | 137 `26586a635130` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.0115 | 0 |  |
| 3200 | 100 | 1.98 | 0.0102 | 0 |  |
| 4800 | 100 | 1.98 | 0.00868 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.97 | 3 of 3 |
| relaxation | rejected | 0.00042 | 0 of 3 |
| logistic | rejected | 0.00023 | 0 of 3 |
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
| shifted_power | 0 | c = 2.006 ± 0.0083, a = -2.915 ± 0.73, b = -0.5834 ± 0.059 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.006 ± 0.0083, a = -2.915 ± 0.73, b = -0.5834 ± 0.059 | yes |
| relaxation | 24 | c = 1.973 ± 0.0028, a = -0.2161 ± 0.0089, tau = 295.6 ± 22 | yes |
| logistic | 26 | c = 1.973 ± 0.0027, k = 0.003559 ± 0.00026, x0 = -595.4 ± 54 | yes |
| logarithmic | 110 | a = 0.04359 ± 0.0013, b = 1.639 ± 0.0086 | yes |
| power | 120 | a = 1.661 ± 0.0074, b = 0.02247 ± 0.00068 | yes |
| linear | 550 | a = 2.862e-05 ± 1.1e-06, b = 1.884 ± 0.0021 | yes |
| exponential | 560 | a = 1.885 ± 0.0021, b = 1.453e-05 ± 5.7e-07 | yes |
| exponential_area | 800 | a = 1.902 ± 0.0018, b = 2.471e-09 ± 1.2e-10 | yes |
| constant | 1200 | a = 1.92 ± 0.0016 | yes |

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

Verdict entry 140 `0647e29fa95f`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
