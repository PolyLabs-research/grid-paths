# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 1.791 ± 0.0087, a = -2.79 ± 0.93, b = -0.6541 ± 0.083.
- Refitted to every measured setting: c = 1.791 ± 0.0031, a = -2.872 ± 0.49, b = -0.6616 ± 0.039.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 1.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `beta`, ledger entry 16 `2a6919b269f8` |
| Asked | 2026-12-04T14:13:08+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/parabola/lab/questions/beta.py:run`; 200 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `a11dfbe99c` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/beta-16.jsonl` |
| Questions in this ledger | 2 (this was number 2); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 2,200 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 200 | 1.66 | 0.0667 | 0 |  |
| 150 | 200 | 1.69 | 0.0517 | 0 |  |
| 200 | 200 | 1.7 | 0.0443 | 0 |  |
| 300 | 200 | 1.72 | 0.0345 | 0 |  |
| 400 | 200 | 1.74 | 0.0267 | 0 |  |
| 600 | 200 | 1.75 | 0.0207 | 0 |  |
| 800 | 200 | 1.76 | 0.0167 | 0 |  |
| 1200 | 200 | 1.76 | 0.0125 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9988).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 1.791 ± 0.0087, a = -2.79 ± 0.93, b = -0.6541 ± 0.083 | 0.9988 | yes |
| relaxation | 10 | c = 1.76 ± 0.002, a = -0.1746 ± 0.0081, tau = 184.1 ± 13 | 0.9909 | yes |
| logistic | 11 | c = 1.759 ± 0.002, k = 0.005646 ± 0.0004, x0 = -395.7 ± 36 | 0.9901 | yes |
| logarithmic | 66 | a = 0.04355 ± 0.0012, b = 1.467 ± 0.0072 | 0.9474 | yes |
| power | 72 | a = 1.486 ± 0.0062, b = 0.02519 ± 0.00071 | 0.9434 | yes |
| linear | 370 | a = 8.664e-05 ± 2.8e-06, b = 1.681 ± 0.0016 | 0.719 | yes |
| exponential | 380 | a = 1.682 ± 0.0016, b = 4.95e-05 ± 1.6e-06 | 0.7129 | yes |
| exponential_area | 670 | a = 1.703 ± 0.0012, b = 3.184e-08 ± 1.2e-09 | 0.4976 | yes |
| constant | 1300 | a = 1.722 ± 0.00098 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, the furthest from anything fitted (shifted_power is the only law in play).

### Predictions, recorded before the run (entry 29) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.77 | 1.77 to 1.78 | 20 `81f8ab3c7c9c` |
| shifted_power | 3200 | 1.78 | 1.77 to 1.79 | 20 `81f8ab3c7c9c` |
| shifted_power | 4800 | 1.78 | 1.77 to 1.79 | 20 `81f8ab3c7c9c` |
| relaxation | 2400 | 1.76 | 1.76 to 1.76 | 21 `305a76eff5a3` |
| relaxation | 3200 | 1.76 | 1.76 to 1.76 | 21 `305a76eff5a3` |
| relaxation | 4800 | 1.76 | 1.76 to 1.76 | 21 `305a76eff5a3` |
| logistic | 2400 | 1.76 | 1.76 to 1.76 | 22 `64a90a3c8a86` |
| logistic | 3200 | 1.76 | 1.76 to 1.76 | 22 `64a90a3c8a86` |
| logistic | 4800 | 1.76 | 1.76 to 1.76 | 22 `64a90a3c8a86` |
| logarithmic | 2400 | 1.81 | 1.8 to 1.81 | 23 `e30cb7c90e1b` |
| logarithmic | 3200 | 1.82 | 1.81 to 1.82 | 23 `e30cb7c90e1b` |
| logarithmic | 4800 | 1.84 | 1.83 to 1.84 | 23 `e30cb7c90e1b` |
| power | 2400 | 1.81 | 1.8 to 1.81 | 24 `96a316db6cee` |
| power | 3200 | 1.82 | 1.81 to 1.83 | 24 `96a316db6cee` |
| power | 4800 | 1.84 | 1.83 to 1.85 | 24 `96a316db6cee` |
| linear | 2400 | 1.89 | 1.88 to 1.9 | 25 `9cc9591aa319` |
| linear | 3200 | 1.96 | 1.94 to 1.97 | 25 `9cc9591aa319` |
| linear | 4800 | 2.1 | 2.07 to 2.12 | 25 `9cc9591aa319` |
| exponential | 2400 | 1.89 | 1.88 to 1.91 | 26 `1d3b7ab0dcb2` |
| exponential | 3200 | 1.97 | 1.95 to 1.99 | 26 `1d3b7ab0dcb2` |
| exponential | 4800 | 2.13 | 2.1 to 2.16 | 26 `1d3b7ab0dcb2` |
| exponential_area | 2400 | 2.05 | 2.02 to 2.07 | 27 `6750ae0e466a` |
| exponential_area | 3200 | 2.36 | 2.3 to 2.42 | 27 `6750ae0e466a` |
| exponential_area | 4800 | 3.55 | 3.36 to 3.75 | 27 `6750ae0e466a` |
| constant | 2400 | 1.72 | 1.72 to 1.72 | 28 `21aec2f38369` |
| constant | 3200 | 1.72 | 1.72 to 1.72 | 28 `21aec2f38369` |
| constant | 4800 | 1.72 | 1.72 to 1.72 | 28 `21aec2f38369` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 200 | 1.77 | 0.00871 | 0 |  |
| 3200 | 200 | 1.78 | 0.00595 | 0 |  |
| 4800 | 200 | 1.78 | 0.00505 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 1 | 3 of 3 |
| relaxation | rejected | 7.5e-10 | 0 of 3 |
| logistic | rejected | 2.8e-10 | 0 of 3 |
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
| shifted_power | 0 | c = 1.791 ± 0.0031, a = -2.872 ± 0.49, b = -0.6616 ± 0.039 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 1.791 ± 0.0031, a = -2.872 ± 0.49, b = -0.6616 ± 0.039 | yes |
| relaxation | 65 | c = 1.772 ± 0.0012, a = -0.1607 ± 0.0046, tau = 261.4 ± 12 | yes |
| logistic | 69 | c = 1.772 ± 0.0012, k = 0.003983 ± 0.00019, x0 = -583.9 ± 34 | yes |
| logarithmic | 330 | a = 0.03036 ± 0.00059, b = 1.541 ± 0.0039 | yes |
| power | 350 | a = 1.552 ± 0.0035, b = 0.01734 ± 0.00034 | yes |
| linear | 1400 | a = 1.958e-05 ± 5e-07, b = 1.712 ± 0.00096 | yes |
| exponential | 1400 | a = 1.712 ± 0.00095, b = 1.105e-05 ± 2.8e-07 | yes |
| exponential_area | 2000 | a = 1.724 ± 0.00082, b = 1.868e-09 ± 6.1e-11 | yes |
| constant | 3000 | a = 1.736 ± 0.00072 | yes |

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

Verdict entry 31 `10f6eb8f2832`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
