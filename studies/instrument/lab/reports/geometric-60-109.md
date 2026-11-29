# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 1.995 ± 0.016, a = -6.021 ± 3.1, b = -0.7335 ± 0.12.
- Refitted to every measured setting: c = 1.997 ± 0.0062, a = -5.724 ± 1.5, b = -0.7209 ± 0.06.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.99.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-60`, ledger entry 109 `b092223903ab` |
| Asked | 2026-11-29T17:16:56+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-60.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-60-109.jsonl` |
| Questions in this ledger | 7 (this was number 7); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.79 | 0.119 | 0 |  |
| 150 | 100 | 1.85 | 0.0745 | 0 |  |
| 200 | 100 | 1.87 | 0.0649 | 0 |  |
| 300 | 100 | 1.9 | 0.0484 | 0 |  |
| 400 | 100 | 1.92 | 0.0401 | 0 |  |
| 600 | 100 | 1.94 | 0.0339 | 0 |  |
| 800 | 100 | 1.95 | 0.0274 | 0 |  |
| 1200 | 100 | 1.96 | 0.0195 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9940).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 1.995 ± 0.016, a = -6.021 ± 3.1, b = -0.7335 ± 0.12 | 0.994 | yes |
| relaxation | 8.6 | c = 1.955 ± 0.0045, a = -0.281 ± 0.02, tau = 173.9 ± 18 | 0.9804 | yes |
| logistic | 9.5 | c = 1.954 ± 0.0044, k = 0.006056 ± 0.00062, x0 = -302.5 ± 42 | 0.9789 | yes |
| logarithmic | 36 | a = 0.06803 ± 0.0028, b = 1.5 ± 0.016 | 0.9331 | yes |
| power | 40 | a = 1.54 ± 0.013, b = 0.03564 ± 0.0015 | 0.927 | yes |
| linear | 180 | a = 0.0001351 ± 6.5e-06, b = 1.834 ± 0.0037 | 0.7002 | yes |
| exponential | 190 | a = 1.836 ± 0.0036, b = 6.958e-05 ± 3.3e-06 | 0.6916 | yes |
| exponential_area | 320 | a = 1.868 ± 0.0028, b = 4.456e-08 ± 2.6e-09 | 0.4785 | yes |
| constant | 620 | a = 1.897 ± 0.0022 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 16 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 122) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.96 to 1.99 | 113 `3b8d8c3891bc` |
| shifted_power | 3200 | 1.98 | 1.96 to 2 | 113 `3b8d8c3891bc` |
| shifted_power | 4800 | 1.98 | 1.96 to 2 | 113 `3b8d8c3891bc` |
| relaxation | 2400 | 1.95 | 1.95 to 1.96 | 114 `807aeea7da80` |
| relaxation | 3200 | 1.95 | 1.95 to 1.96 | 114 `807aeea7da80` |
| relaxation | 4800 | 1.95 | 1.95 to 1.96 | 114 `807aeea7da80` |
| logistic | 2400 | 1.95 | 1.95 to 1.96 | 115 `92448ea67302` |
| logistic | 3200 | 1.95 | 1.95 to 1.96 | 115 `92448ea67302` |
| logistic | 4800 | 1.95 | 1.95 to 1.96 | 115 `92448ea67302` |
| logarithmic | 2400 | 2.03 | 2.02 to 2.04 | 116 `e91257483618` |
| logarithmic | 3200 | 2.05 | 2.04 to 2.06 | 116 `e91257483618` |
| logarithmic | 4800 | 2.08 | 2.06 to 2.09 | 116 `e91257483618` |
| power | 2400 | 2.03 | 2.02 to 2.04 | 117 `844ac8ab7abd` |
| power | 3200 | 2.05 | 2.04 to 2.07 | 117 `844ac8ab7abd` |
| power | 4800 | 2.08 | 2.07 to 2.1 | 117 `844ac8ab7abd` |
| linear | 2400 | 2.16 | 2.13 to 2.18 | 118 `b8ef9be3a47f` |
| linear | 3200 | 2.27 | 2.23 to 2.3 | 118 `b8ef9be3a47f` |
| linear | 4800 | 2.48 | 2.43 to 2.54 | 118 `b8ef9be3a47f` |
| exponential | 2400 | 2.17 | 2.14 to 2.2 | 119 `883fa362025e` |
| exponential | 3200 | 2.29 | 2.25 to 2.34 | 119 `883fa362025e` |
| exponential | 4800 | 2.56 | 2.49 to 2.64 | 119 `883fa362025e` |
| exponential_area | 2400 | 2.41 | 2.35 to 2.48 | 120 `61a2216e548f` |
| exponential_area | 3200 | 2.95 | 2.8 to 3.1 | 120 `61a2216e548f` |
| exponential_area | 4800 | 5.22 | 4.65 to 5.85 | 120 `61a2216e548f` |
| constant | 2400 | 1.9 | 1.89 to 1.9 | 121 `b517762f2ba8` |
| constant | 3200 | 1.9 | 1.89 to 1.9 | 121 `b517762f2ba8` |
| constant | 4800 | 1.9 | 1.89 to 1.9 | 121 `b517762f2ba8` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.98 | 0.012 | 0 |  |
| 3200 | 100 | 1.98 | 0.0107 | 0 |  |
| 4800 | 100 | 1.99 | 0.00863 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.99 | 3 of 3 |
| relaxation | rejected | 0.00021 | 0 of 3 |
| logistic | rejected | 0.00013 | 0 of 3 |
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
| shifted_power | 0 | c = 1.997 ± 0.0062, a = -5.724 ± 1.5, b = -0.7209 ± 0.06 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 1.997 ± 0.0062, a = -5.724 ± 1.5, b = -0.7209 ± 0.06 | yes |
| relaxation | 34 | c = 1.972 ± 0.0027, a = -0.2573 ± 0.011, tau = 240.2 ± 17 | yes |
| logistic | 36 | c = 1.972 ± 0.0027, k = 0.004395 ± 0.00031, x0 = -439.3 ± 40 | yes |
| logarithmic | 170 | a = 0.04661 ± 0.0014, b = 1.619 ± 0.0088 | yes |
| power | 180 | a = 1.644 ± 0.0076, b = 0.02399 ± 0.0007 | yes |
| linear | 680 | a = 2.988e-05 ± 1.2e-06, b = 1.881 ± 0.0022 | yes |
| exponential | 690 | a = 1.882 ± 0.0022, b = 1.515e-05 ± 5.9e-07 | yes |
| exponential_area | 940 | a = 1.901 ± 0.0019, b = 2.556e-09 ± 1.3e-10 | yes |
| constant | 1300 | a = 1.919 ± 0.0017 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | inconclusive | yes |
| without the 2 smallest | shifted_power | found | yes |
| without 100 | shifted_power | inconclusive | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | found | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 124 `78020cd9ad97`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
