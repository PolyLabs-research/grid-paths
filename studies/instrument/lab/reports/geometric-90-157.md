# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.023 ± 0.028, a = -2.313 ± 1, b = -0.5162 ± 0.12.
- Refitted to every measured setting: c = 2.005 ± 0.0075, a = -3.098 ± 0.74, b = -0.5974 ± 0.056.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.88.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-90`, ledger entry 157 `b059661a2d48` |
| Asked | 2026-11-29T17:24:52+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-90.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-90-157.jsonl` |
| Questions in this ledger | 10 (this was number 10); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.81 | 0.1 | 0 |  |
| 150 | 100 | 1.85 | 0.078 | 0 |  |
| 200 | 100 | 1.87 | 0.0613 | 0 |  |
| 300 | 100 | 1.91 | 0.0484 | 0 |  |
| 400 | 100 | 1.91 | 0.045 | 0 |  |
| 600 | 100 | 1.95 | 0.0325 | 0 |  |
| 800 | 100 | 1.95 | 0.0263 | 0 |  |
| 1200 | 100 | 1.96 | 0.0188 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: relaxation (r2=0.9940).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| relaxation | 0 | c = 1.957 ± 0.0047, a = -0.2317 ± 0.014, tau = 210.4 ± 23 | 0.994 | yes |
| logistic | 0.25 | c = 1.957 ± 0.0046, k = 0.005003 ± 0.00054, x0 = -407.5 ± 55 | 0.9936 | yes |
| shifted_power | 1.7 | c = 2.023 ± 0.028, a = -2.313 ± 1, b = -0.5162 ± 0.12 | 0.9913 | yes |
| logarithmic | 21 | a = 0.06187 ± 0.0026, b = 1.538 ± 0.015 | 0.9564 | yes |
| power | 24 | a = 1.571 ± 0.012, b = 0.03243 ± 0.0013 | 0.9519 | yes |
| linear | 150 | a = 0.0001244 ± 5.9e-06, b = 1.841 ± 0.0034 | 0.7365 | yes |
| exponential | 160 | a = 1.843 ± 0.0033, b = 6.411e-05 ± 3e-06 | 0.7283 | yes |
| exponential_area | 300 | a = 1.872 ± 0.0025, b = 4.116e-08 ± 2.3e-09 | 0.5063 | yes |
| constant | 600 | a = 1.899 ± 0.002 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where relaxation, logistic, shifted_power disagree most.

Can these settings decide between relaxation and logistic? Not in expectation: a BIC difference of 0.025 over all 11 settings, against a margin of 10; about 390x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 170) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| relaxation | 2400 | 1.96 | 1.95 to 1.97 | 161 `968844898ea5` |
| relaxation | 3200 | 1.96 | 1.95 to 1.97 | 161 `968844898ea5` |
| relaxation | 4800 | 1.96 | 1.95 to 1.97 | 161 `968844898ea5` |
| logistic | 2400 | 1.96 | 1.95 to 1.97 | 162 `5c9d84292f27` |
| logistic | 3200 | 1.96 | 1.95 to 1.97 | 162 `5c9d84292f27` |
| logistic | 4800 | 1.96 | 1.95 to 1.97 | 162 `5c9d84292f27` |
| shifted_power | 2400 | 1.98 | 1.97 to 2 | 163 `b8d9d551f87f` |
| shifted_power | 3200 | 1.99 | 1.97 to 2.01 | 163 `b8d9d551f87f` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.02 | 163 `b8d9d551f87f` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.03 | 164 `77d2d564f0e4` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.05 | 164 `77d2d564f0e4` |
| logarithmic | 4800 | 2.06 | 2.05 to 2.08 | 164 `77d2d564f0e4` |
| power | 2400 | 2.02 | 2.01 to 2.03 | 165 `c14f3396fd25` |
| power | 3200 | 2.04 | 2.03 to 2.05 | 165 `c14f3396fd25` |
| power | 4800 | 2.07 | 2.05 to 2.08 | 165 `c14f3396fd25` |
| linear | 2400 | 2.14 | 2.12 to 2.16 | 166 `56997be9593f` |
| linear | 3200 | 2.24 | 2.21 to 2.27 | 166 `56997be9593f` |
| linear | 4800 | 2.44 | 2.39 to 2.49 | 166 `56997be9593f` |
| exponential | 2400 | 2.15 | 2.12 to 2.18 | 167 `9cd383f453a4` |
| exponential | 3200 | 2.26 | 2.23 to 2.3 | 167 `9cd383f453a4` |
| exponential | 4800 | 2.51 | 2.44 to 2.57 | 167 `9cd383f453a4` |
| exponential_area | 2400 | 2.37 | 2.31 to 2.43 | 168 `3fdb3659683b` |
| exponential_area | 3200 | 2.85 | 2.73 to 2.99 | 168 `3fdb3659683b` |
| exponential_area | 4800 | 4.83 | 4.35 to 5.37 | 168 `3fdb3659683b` |
| constant | 2400 | 1.9 | 1.9 to 1.9 | 169 `10367f4aec34` |
| constant | 3200 | 1.9 | 1.9 to 1.9 | 169 `10367f4aec34` |
| constant | 4800 | 1.9 | 1.9 to 1.9 | 169 `10367f4aec34` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.013 | 0 |  |
| 3200 | 100 | 1.98 | 0.0104 | 0 |  |
| 4800 | 100 | 1.98 | 0.00797 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| relaxation | rejected | 0.0014 | 0 of 3 |
| logistic | rejected | 0.00086 | 0 of 3 |
| shifted_power | consistent | 0.88 | 3 of 3 |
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
| shifted_power | 0 | c = 2.005 ± 0.0075, a = -3.098 ± 0.74, b = -0.5974 ± 0.056 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.005 ± 0.0075, a = -3.098 ± 0.74, b = -0.5974 ± 0.056 | yes |
| relaxation | 15 | c = 1.973 ± 0.0026, a = -0.2216 ± 0.0088, tau = 282.4 ± 20 | yes |
| logistic | 17 | c = 1.973 ± 0.0026, k = 0.003732 ± 0.00026, x0 = -560.4 ± 48 | yes |
| logarithmic | 130 | a = 0.04355 ± 0.0012, b = 1.64 ± 0.0081 | yes |
| power | 140 | a = 1.661 ± 0.007, b = 0.02245 ± 0.00064 | yes |
| linear | 640 | a = 2.838e-05 ± 1.1e-06, b = 1.885 ± 0.002 | yes |
| exponential | 640 | a = 1.885 ± 0.002, b = 1.44e-05 ± 5.4e-07 | yes |
| exponential_area | 910 | a = 1.903 ± 0.0017, b = 2.445e-09 ± 1.2e-10 | yes |
| constant | 1400 | a = 1.921 ± 0.0015 | yes |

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
| without 800 | shifted_power | inconclusive | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 172 `bf3b7f9c4d9f`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
