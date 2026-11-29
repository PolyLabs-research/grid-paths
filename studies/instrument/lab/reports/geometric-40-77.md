# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.011 ± 0.025, a = -3.018 ± 1.5, b = -0.5794 ± 0.13.
- Refitted to every measured setting: c = 2.003 ± 0.0078, a = -3.525 ± 0.92, b = -0.6211 ± 0.061.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.98.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-40`, ledger entry 77 `2487c3d1cca0` |
| Asked | 2026-11-29T17:11:10+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-40.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-40-77.jsonl` |
| Questions in this ledger | 5 (this was number 5); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.8 | 0.111 | 0 |  |
| 150 | 100 | 1.85 | 0.0824 | 0 |  |
| 200 | 100 | 1.87 | 0.075 | 0 |  |
| 300 | 100 | 1.9 | 0.0516 | 0 |  |
| 400 | 100 | 1.92 | 0.0409 | 0 |  |
| 600 | 100 | 1.94 | 0.0353 | 0 |  |
| 800 | 100 | 1.95 | 0.0258 | 0 |  |
| 1200 | 100 | 1.96 | 0.018 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9966).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.011 ± 0.025, a = -3.018 ± 1.5, b = -0.5794 ± 0.13 | 0.9966 | yes |
| relaxation | 4.7 | c = 1.955 ± 0.005, a = -0.2427 ± 0.017, tau = 200.1 ± 24 | 0.9877 | yes |
| logistic | 5.3 | c = 1.955 ± 0.0049, k = 0.005261 ± 0.00061, x0 = -378 ± 55 | 0.9867 | yes |
| logarithmic | 19 | a = 0.0636 ± 0.0028, b = 1.526 ± 0.017 | 0.9562 | yes |
| power | 22 | a = 1.561 ± 0.014, b = 0.03336 ± 0.0015 | 0.9513 | yes |
| linear | 130 | a = 0.0001282 ± 6.5e-06, b = 1.838 ± 0.0037 | 0.7396 | yes |
| exponential | 140 | a = 1.84 ± 0.0036, b = 6.612e-05 ± 3.4e-06 | 0.7315 | yes |
| exponential_area | 250 | a = 1.87 ± 0.0028, b = 4.282e-08 ± 2.6e-09 | 0.5175 | yes |
| constant | 520 | a = 1.897 ± 0.0023 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 15 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 90) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.96 to 2 | 81 `9a32227f6667` |
| shifted_power | 3200 | 1.98 | 1.96 to 2 | 81 `9a32227f6667` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.01 | 81 `9a32227f6667` |
| relaxation | 2400 | 1.96 | 1.95 to 1.96 | 82 `fe241fadfdb9` |
| relaxation | 3200 | 1.96 | 1.95 to 1.96 | 82 `fe241fadfdb9` |
| relaxation | 4800 | 1.96 | 1.95 to 1.96 | 82 `fe241fadfdb9` |
| logistic | 2400 | 1.95 | 1.95 to 1.96 | 83 `a68292749db3` |
| logistic | 3200 | 1.95 | 1.95 to 1.96 | 83 `a68292749db3` |
| logistic | 4800 | 1.95 | 1.95 to 1.96 | 83 `a68292749db3` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.03 | 84 `fc958d7f4f58` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.05 | 84 `fc958d7f4f58` |
| logarithmic | 4800 | 2.07 | 2.05 to 2.08 | 84 `fc958d7f4f58` |
| power | 2400 | 2.02 | 2.01 to 2.04 | 85 `cd7b8b394d55` |
| power | 3200 | 2.04 | 2.03 to 2.06 | 85 `cd7b8b394d55` |
| power | 4800 | 2.07 | 2.05 to 2.09 | 85 `cd7b8b394d55` |
| linear | 2400 | 2.15 | 2.12 to 2.17 | 86 `4e43f64e66a8` |
| linear | 3200 | 2.25 | 2.21 to 2.28 | 86 `4e43f64e66a8` |
| linear | 4800 | 2.45 | 2.4 to 2.51 | 86 `4e43f64e66a8` |
| exponential | 2400 | 2.16 | 2.13 to 2.18 | 87 `2cb4ae092765` |
| exponential | 3200 | 2.27 | 2.23 to 2.31 | 87 `2cb4ae092765` |
| exponential | 4800 | 2.53 | 2.46 to 2.6 | 87 `2cb4ae092765` |
| exponential_area | 2400 | 2.39 | 2.33 to 2.46 | 88 `72d6b70ff799` |
| exponential_area | 3200 | 2.9 | 2.76 to 3.05 | 88 `72d6b70ff799` |
| exponential_area | 4800 | 5.01 | 4.47 to 5.63 | 88 `72d6b70ff799` |
| constant | 2400 | 1.9 | 1.89 to 1.9 | 89 `30345edb6bd6` |
| constant | 3200 | 1.9 | 1.89 to 1.9 | 89 `30345edb6bd6` |
| constant | 4800 | 1.9 | 1.89 to 1.9 | 89 `30345edb6bd6` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.0129 | 0 |  |
| 3200 | 100 | 1.98 | 0.011 | 0 |  |
| 4800 | 100 | 1.99 | 0.00912 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.98 | 3 of 3 |
| relaxation | rejected | 0.0012 | 0 of 3 |
| logistic | rejected | 0.00074 | 0 of 3 |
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
| shifted_power | 0 | c = 2.003 ± 0.0078, a = -3.525 ± 0.92, b = -0.6211 ± 0.061 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.003 ± 0.0078, a = -3.525 ± 0.92, b = -0.6211 ± 0.061 | yes |
| relaxation | 24 | c = 1.973 ± 0.0029, a = -0.2276 ± 0.0097, tau = 281 ± 21 | yes |
| logistic | 26 | c = 1.973 ± 0.0028, k = 0.003749 ± 0.00028, x0 = -550.3 ± 51 | yes |
| logarithmic | 120 | a = 0.04476 ± 0.0014, b = 1.631 ± 0.0089 | yes |
| power | 130 | a = 1.653 ± 0.0077, b = 0.02308 ± 0.00071 | yes |
| linear | 550 | a = 2.918e-05 ± 1.2e-06, b = 1.882 ± 0.0022 | yes |
| exponential | 560 | a = 1.883 ± 0.0022, b = 1.481e-05 ± 6e-07 | yes |
| exponential_area | 790 | a = 1.901 ± 0.0019, b = 2.513e-09 ± 1.3e-10 | yes |
| constant | 1200 | a = 1.919 ± 0.0017 | yes |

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

Verdict entry 92 `506991e21eb5`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
