# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.008 ± 0.022, a = -3.331 ± 1.6, b = -0.6065 ± 0.13.
- Refitted to every measured setting: c = 2.001 ± 0.007, a = -3.877 ± 1, b = -0.6468 ± 0.06.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.98.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `exponential`, ledger entry 0 `4e5b46fed8a1` |
| Asked | 2026-11-29T17:03:32+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/exponential.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/exponential-0.jsonl` |
| Questions in this ledger | 1 (this was number 1); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.81 | 0.105 | 0 |  |
| 150 | 100 | 1.84 | 0.0757 | 0 |  |
| 200 | 100 | 1.88 | 0.0721 | 0 |  |
| 300 | 100 | 1.91 | 0.0508 | 0 |  |
| 400 | 100 | 1.92 | 0.0374 | 0 |  |
| 600 | 100 | 1.94 | 0.0331 | 0 |  |
| 800 | 100 | 1.95 | 0.0284 | 0 |  |
| 1200 | 100 | 1.96 | 0.0233 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9922).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.008 ± 0.022, a = -3.331 ± 1.6, b = -0.6065 ± 0.13 | 0.9922 | yes |
| relaxation | 0.98 | c = 1.955 ± 0.0045, a = -0.2516 ± 0.018, tau = 185 ± 20 | 0.9905 | yes |
| logistic | 1.3 | c = 1.954 ± 0.0044, k = 0.005712 ± 0.00062, x0 = -341 ± 48 | 0.9899 | yes |
| logarithmic | 24 | a = 0.06304 ± 0.0027, b = 1.532 ± 0.016 | 0.9461 | yes |
| power | 27 | a = 1.566 ± 0.013, b = 0.03301 ± 0.0014 | 0.941 | yes |
| linear | 150 | a = 0.000126 ± 6.2e-06, b = 1.841 ± 0.0036 | 0.7206 | yes |
| exponential | 160 | a = 1.843 ± 0.0035, b = 6.493e-05 ± 3.2e-06 | 0.7126 | yes |
| exponential_area | 280 | a = 1.872 ± 0.0027, b = 4.182e-08 ± 2.5e-09 | 0.4985 | yes |
| constant | 560 | a = 1.9 ± 0.0022 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 15 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 13) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.96 to 1.99 | 4 `81d41bed064d` |
| shifted_power | 3200 | 1.98 | 1.96 to 2 | 4 `81d41bed064d` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.01 | 4 `81d41bed064d` |
| relaxation | 2400 | 1.95 | 1.95 to 1.96 | 5 `40dde6f11301` |
| relaxation | 3200 | 1.95 | 1.95 to 1.96 | 5 `40dde6f11301` |
| relaxation | 4800 | 1.95 | 1.95 to 1.96 | 5 `40dde6f11301` |
| logistic | 2400 | 1.95 | 1.95 to 1.96 | 6 `9d8f71fb7a65` |
| logistic | 3200 | 1.95 | 1.95 to 1.96 | 6 `9d8f71fb7a65` |
| logistic | 4800 | 1.95 | 1.95 to 1.96 | 6 `9d8f71fb7a65` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.03 | 7 `994ff133cc61` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.05 | 7 `994ff133cc61` |
| logarithmic | 4800 | 2.07 | 2.05 to 2.08 | 7 `994ff133cc61` |
| power | 2400 | 2.03 | 2.01 to 2.04 | 8 `e8c4b9601f6f` |
| power | 3200 | 2.04 | 2.03 to 2.06 | 8 `e8c4b9601f6f` |
| power | 4800 | 2.07 | 2.06 to 2.09 | 8 `e8c4b9601f6f` |
| linear | 2400 | 2.14 | 2.12 to 2.17 | 9 `7408ef214468` |
| linear | 3200 | 2.24 | 2.21 to 2.28 | 9 `7408ef214468` |
| linear | 4800 | 2.45 | 2.39 to 2.5 | 9 `7408ef214468` |
| exponential | 2400 | 2.15 | 2.13 to 2.18 | 10 `ac76eba2877a` |
| exponential | 3200 | 2.27 | 2.23 to 2.31 | 10 `ac76eba2877a` |
| exponential | 4800 | 2.52 | 2.45 to 2.59 | 10 `ac76eba2877a` |
| exponential_area | 2400 | 2.38 | 2.32 to 2.45 | 11 `34f421f40cc8` |
| exponential_area | 3200 | 2.87 | 2.74 to 3.01 | 11 `34f421f40cc8` |
| exponential_area | 4800 | 4.91 | 4.4 to 5.48 | 11 `34f421f40cc8` |
| constant | 2400 | 1.9 | 1.9 to 1.9 | 12 `a2ed6611f587` |
| constant | 3200 | 1.9 | 1.9 to 1.9 | 12 `a2ed6611f587` |
| constant | 4800 | 1.9 | 1.9 to 1.9 | 12 `a2ed6611f587` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.013 | 0 |  |
| 3200 | 100 | 1.98 | 0.0102 | 0 |  |
| 4800 | 100 | 1.98 | 0.00749 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.98 | 3 of 3 |
| relaxation | rejected | 0.00033 | 0 of 3 |
| logistic | rejected | 0.00018 | 0 of 3 |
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
| shifted_power | 0 | c = 2.001 ± 0.007, a = -3.877 ± 1, b = -0.6468 ± 0.06 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.001 ± 0.007, a = -3.877 ± 1, b = -0.6468 ± 0.06 | yes |
| relaxation | 22 | c = 1.972 ± 0.0027, a = -0.2331 ± 0.01, tau = 258 ± 19 | yes |
| logistic | 24 | c = 1.972 ± 0.0026, k = 0.004093 ± 0.0003, x0 = -497.4 ± 46 | yes |
| logarithmic | 140 | a = 0.04391 ± 0.0013, b = 1.638 ± 0.0085 | yes |
| power | 150 | a = 1.66 ± 0.0074, b = 0.02261 ± 0.00068 | yes |
| linear | 610 | a = 2.841e-05 ± 1.1e-06, b = 1.885 ± 0.0021 | yes |
| exponential | 610 | a = 1.886 ± 0.0021, b = 1.441e-05 ± 5.7e-07 | yes |
| exponential_area | 860 | a = 1.903 ± 0.0018, b = 2.441e-09 ± 1.2e-10 | yes |
| constant | 1300 | a = 1.921 ± 0.0016 | yes |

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

Verdict entry 15 `4ac924882ab0`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
