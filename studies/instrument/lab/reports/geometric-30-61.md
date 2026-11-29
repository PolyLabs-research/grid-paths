# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.016 ± 0.025, a = -3.091 ± 1.4, b = -0.5697 ± 0.12.
- Refitted to every measured setting: c = 2.002 ± 0.0072, a = -4.013 ± 0.97, b = -0.6397 ± 0.056.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.92.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-30`, ledger entry 61 `8050548cd842` |
| Asked | 2026-11-29T17:08:52+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-30.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-30-61.jsonl` |
| Questions in this ledger | 4 (this was number 4); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.8 | 0.107 | 0 |  |
| 150 | 100 | 1.84 | 0.077 | 0 |  |
| 200 | 100 | 1.87 | 0.0633 | 0 |  |
| 300 | 100 | 1.89 | 0.0507 | 0 |  |
| 400 | 100 | 1.92 | 0.0459 | 0 |  |
| 600 | 100 | 1.93 | 0.0346 | 0 |  |
| 800 | 100 | 1.95 | 0.0257 | 0 |  |
| 1200 | 100 | 1.96 | 0.0207 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9980).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.016 ± 0.025, a = -3.091 ± 1.4, b = -0.5697 ± 0.12 | 0.998 | yes |
| relaxation | 5.9 | c = 1.955 ± 0.0048, a = -0.2579 ± 0.016, tau = 200.1 ± 21 | 0.9889 | yes |
| logistic | 6.6 | c = 1.954 ± 0.0047, k = 0.005284 ± 0.00055, x0 = -363.5 ± 48 | 0.9878 | yes |
| logarithmic | 23 | a = 0.06766 ± 0.0027, b = 1.498 ± 0.016 | 0.9587 | yes |
| power | 27 | a = 1.538 ± 0.013, b = 0.03556 ± 0.0014 | 0.9536 | yes |
| linear | 160 | a = 0.0001367 ± 6.3e-06, b = 1.83 ± 0.0036 | 0.7439 | yes |
| exponential | 170 | a = 1.832 ± 0.0035, b = 7.058e-05 ± 3.2e-06 | 0.7354 | yes |
| exponential_area | 310 | a = 1.864 ± 0.0027, b = 4.581e-08 ± 2.5e-09 | 0.5225 | yes |
| constant | 640 | a = 1.893 ± 0.0022 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 18 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 74) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.96 to 2 | 65 `1b7f27bf943b` |
| shifted_power | 3200 | 1.99 | 1.97 to 2 | 65 `1b7f27bf943b` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.01 | 65 `1b7f27bf943b` |
| relaxation | 2400 | 1.95 | 1.95 to 1.96 | 66 `63daa1e0339a` |
| relaxation | 3200 | 1.95 | 1.95 to 1.96 | 66 `63daa1e0339a` |
| relaxation | 4800 | 1.95 | 1.95 to 1.96 | 66 `63daa1e0339a` |
| logistic | 2400 | 1.95 | 1.94 to 1.96 | 67 `2146d1a54dda` |
| logistic | 3200 | 1.95 | 1.94 to 1.96 | 67 `2146d1a54dda` |
| logistic | 4800 | 1.95 | 1.94 to 1.96 | 67 `2146d1a54dda` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.04 | 68 `333048099729` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.06 | 68 `333048099729` |
| logarithmic | 4800 | 2.07 | 2.06 to 2.09 | 68 `333048099729` |
| power | 2400 | 2.03 | 2.02 to 2.04 | 69 `e27553f4512a` |
| power | 3200 | 2.05 | 2.04 to 2.06 | 69 `e27553f4512a` |
| power | 4800 | 2.08 | 2.06 to 2.09 | 69 `e27553f4512a` |
| linear | 2400 | 2.16 | 2.13 to 2.18 | 70 `4fa256a64bf9` |
| linear | 3200 | 2.27 | 2.23 to 2.3 | 70 `4fa256a64bf9` |
| linear | 4800 | 2.49 | 2.43 to 2.54 | 70 `4fa256a64bf9` |
| exponential | 2400 | 2.17 | 2.14 to 2.2 | 71 `18c5d6984baa` |
| exponential | 3200 | 2.3 | 2.26 to 2.34 | 71 `18c5d6984baa` |
| exponential | 4800 | 2.57 | 2.5 to 2.64 | 71 `18c5d6984baa` |
| exponential_area | 2400 | 2.43 | 2.36 to 2.49 | 72 `9ba3914ae475` |
| exponential_area | 3200 | 2.98 | 2.84 to 3.13 | 72 `9ba3914ae475` |
| exponential_area | 4800 | 5.35 | 4.79 to 5.98 | 72 `9ba3914ae475` |
| constant | 2400 | 1.89 | 1.89 to 1.9 | 73 `e7a1d38d4243` |
| constant | 3200 | 1.89 | 1.89 to 1.9 | 73 `e7a1d38d4243` |
| constant | 4800 | 1.89 | 1.89 to 1.9 | 73 `e7a1d38d4243` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.013 | 0 |  |
| 3200 | 100 | 1.98 | 0.0107 | 0 |  |
| 4800 | 100 | 1.98 | 0.00905 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.92 | 3 of 3 |
| relaxation | rejected | 0.00098 | 0 of 3 |
| logistic | rejected | 0.00055 | 0 of 3 |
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
| shifted_power | 0 | c = 2.002 ± 0.0072, a = -4.013 ± 0.97, b = -0.6397 ± 0.056 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.002 ± 0.0072, a = -4.013 ± 0.97, b = -0.6397 ± 0.056 | yes |
| relaxation | 25 | c = 1.972 ± 0.0027, a = -0.2428 ± 0.0096, tau = 272.2 ± 19 | yes |
| logistic | 28 | c = 1.971 ± 0.0027, k = 0.003881 ± 0.00027, x0 = -513.1 ± 44 | yes |
| logarithmic | 150 | a = 0.04695 ± 0.0013, b = 1.613 ± 0.0086 | yes |
| power | 160 | a = 1.638 ± 0.0074, b = 0.02423 ± 0.00068 | yes |
| linear | 680 | a = 3.04e-05 ± 1.1e-06, b = 1.877 ± 0.0021 | yes |
| exponential | 690 | a = 1.878 ± 0.0021, b = 1.543e-05 ± 5.7e-07 | yes |
| exponential_area | 970 | a = 1.897 ± 0.0018, b = 2.608e-09 ± 1.2e-10 | yes |
| constant | 1400 | a = 1.916 ± 0.0016 | yes |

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

Verdict entry 76 `b9c1edf10502`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
