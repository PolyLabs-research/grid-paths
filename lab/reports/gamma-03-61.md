# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): a = -2.808 ± 1.4, b = -0.5615 ± 0.13, c = 2.041 ± 0.028.
- Refitted to every measured setting: a = -3.095 ± 0.8, b = -0.5883 ± 0.062, c = 2.035 ± 0.0088.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.99.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `gamma-03`, ledger entry 61 `b2074e1a3766` |
| Asked | 2026-11-29T17:45:26+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/questions/gamma-03.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `bf2b09ee79`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-03-61.jsonl` |
| Questions in this ledger | 15 (this was number 4); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.83 | 0.112 | 0 |  |
| 150 | 100 | 1.87 | 0.0917 | 0 |  |
| 200 | 100 | 1.89 | 0.0718 | 0 |  |
| 300 | 100 | 1.94 | 0.0527 | 0 |  |
| 400 | 100 | 1.95 | 0.0463 | 0 |  |
| 600 | 100 | 1.96 | 0.0336 | 0 |  |
| 800 | 100 | 1.98 | 0.0247 | 0 |  |
| 1200 | 100 | 1.99 | 0.0207 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9936).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -2.808 ± 1.4, b = -0.5615 ± 0.13, c = 2.041 ± 0.028 | 0.9936 | yes |
| relaxation | 1.9 | a = -0.2436 ± 0.018, c = 1.981 ± 0.0051, tau = 197.9 ± 24 | 0.9898 | yes |
| logistic | 2.2 | c = 1.981 ± 0.005, k = 0.005331 ± 0.00063, x0 = -374.7 ± 57 | 0.989 | yes |
| logarithmic | 17 | a = 0.06335 ± 0.0029, b = 1.554 ± 0.017 | 0.9542 | yes |
| power | 20 | a = 1.589 ± 0.014, b = 0.03277 ± 0.0015 | 0.9494 | yes |
| linear | 130 | a = 0.0001275 ± 6.7e-06, b = 1.865 ± 0.0038 | 0.7359 | yes |
| exponential | 130 | a = 1.866 ± 0.0037, b = 6.486e-05 ± 3.4e-06 | 0.7279 | yes |
| exponential_area | 240 | a = 1.896 ± 0.0029, b = 4.191e-08 ± 2.6e-09 | 0.5128 | yes |
| constant | 490 | a = 1.924 ± 0.0023 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 14 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 74) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 2.01 | 1.99 to 2.02 | 65 `297d610d8af7` |
| shifted_power | 3200 | 2.01 | 1.99 to 2.03 | 65 `297d610d8af7` |
| shifted_power | 4800 | 2.02 | 1.99 to 2.04 | 65 `297d610d8af7` |
| relaxation | 2400 | 1.98 | 1.97 to 1.99 | 66 `b6fcea0e63f2` |
| relaxation | 3200 | 1.98 | 1.97 to 1.99 | 66 `b6fcea0e63f2` |
| relaxation | 4800 | 1.98 | 1.97 to 1.99 | 66 `b6fcea0e63f2` |
| logistic | 2400 | 1.98 | 1.97 to 1.99 | 67 `14fa2536abc6` |
| logistic | 3200 | 1.98 | 1.97 to 1.99 | 67 `14fa2536abc6` |
| logistic | 4800 | 1.98 | 1.97 to 1.99 | 67 `14fa2536abc6` |
| logarithmic | 2400 | 2.05 | 2.04 to 2.06 | 68 `0d3180ddb4be` |
| logarithmic | 3200 | 2.07 | 2.05 to 2.08 | 68 `0d3180ddb4be` |
| logarithmic | 4800 | 2.09 | 2.08 to 2.11 | 68 `0d3180ddb4be` |
| power | 2400 | 2.05 | 2.04 to 2.06 | 69 `58d7610530fb` |
| power | 3200 | 2.07 | 2.05 to 2.08 | 69 `58d7610530fb` |
| power | 4800 | 2.1 | 2.08 to 2.11 | 69 `58d7610530fb` |
| linear | 2400 | 2.17 | 2.14 to 2.2 | 70 `a8a0c7034aa3` |
| linear | 3200 | 2.27 | 2.24 to 2.31 | 70 `a8a0c7034aa3` |
| linear | 4800 | 2.48 | 2.42 to 2.53 | 70 `a8a0c7034aa3` |
| exponential | 2400 | 2.18 | 2.15 to 2.21 | 71 `ed05c6fe7fee` |
| exponential | 3200 | 2.3 | 2.25 to 2.34 | 71 `ed05c6fe7fee` |
| exponential | 4800 | 2.55 | 2.47 to 2.62 | 71 `ed05c6fe7fee` |
| exponential_area | 2400 | 2.41 | 2.35 to 2.48 | 72 `ef3548388978` |
| exponential_area | 3200 | 2.91 | 2.77 to 3.07 | 72 `ef3548388978` |
| exponential_area | 4800 | 4.98 | 4.43 to 5.6 | 72 `ef3548388978` |
| constant | 2400 | 1.92 | 1.92 to 1.93 | 73 `7c4966bea7d2` |
| constant | 3200 | 1.92 | 1.92 to 1.93 | 73 `7c4966bea7d2` |
| constant | 4800 | 1.92 | 1.92 to 1.93 | 73 `7c4966bea7d2` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 2 | 0.0138 | 0 |  |
| 3200 | 100 | 2.01 | 0.0113 | 0 |  |
| 4800 | 100 | 2.01 | 0.00955 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.99 | 3 of 3 |
| relaxation | rejected | 0.00032 | 0 of 3 |
| logistic | rejected | 0.00018 | 0 of 3 |
| logarithmic | rejected | 2.7e-12 | 0 of 3 |
| power | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(3, 792)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | a = -3.095 ± 0.8, b = -0.5883 ± 0.062, c = 2.035 ± 0.0088 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -3.095 ± 0.8, b = -0.5883 ± 0.062, c = 2.035 ± 0.0088 | yes |
| relaxation | 23 | a = -0.2269 ± 0.0098, c = 2.001 ± 0.003, tau = 288.6 ± 22 | yes |
| logistic | 25 | c = 2.001 ± 0.0029, k = 0.003654 ± 0.00028, x0 = -569.5 ± 54 | yes |
| logarithmic | 100 | a = 0.04534 ± 0.0014, b = 1.654 ± 0.0092 | yes |
| power | 110 | a = 1.677 ± 0.008, b = 0.02306 ± 0.00072 | yes |
| linear | 510 | a = 2.984e-05 ± 1.2e-06, b = 1.909 ± 0.0023 | yes |
| exponential | 520 | a = 1.91 ± 0.0023, b = 1.493e-05 ± 6e-07 | yes |
| exponential_area | 740 | a = 1.928 ± 0.002, b = 2.55e-09 ± 1.3e-10 | yes |
| constant | 1100 | a = 1.947 ± 0.0017 | yes |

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

Verdict entry 76 `896fc273fcdf`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
