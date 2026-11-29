# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): a = -5.649 ± 3, b = -0.7353 ± 0.13, c = 1.991 ± 0.016.
- Refitted to every measured setting: a = -4.454 ± 1.2, b = -0.675 ± 0.061, c = 2 ± 0.0067.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.91.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `gamma-04`, ledger entry 77 `a10c66b9eef5` |
| Asked | 2026-11-29T17:50:17+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/questions/gamma-04.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `bf2b09ee79`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-04-77.jsonl` |
| Questions in this ledger | 15 (this was number 5); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.8 | 0.108 | 0 |  |
| 150 | 100 | 1.85 | 0.0835 | 0 |  |
| 200 | 100 | 1.88 | 0.067 | 0 |  |
| 300 | 100 | 1.91 | 0.0551 | 0 |  |
| 400 | 100 | 1.93 | 0.0429 | 0 |  |
| 600 | 100 | 1.94 | 0.0302 | 0 |  |
| 800 | 100 | 1.95 | 0.0223 | 0 |  |
| 1200 | 100 | 1.96 | 0.0204 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9984).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -5.649 ± 3, b = -0.7353 ± 0.13, c = 1.991 ± 0.016 | 0.9984 | yes |
| relaxation | 3 | a = -0.2704 ± 0.021, c = 1.952 ± 0.0043, tau = 165.5 ± 18 | 0.9931 | yes |
| logistic | 3.5 | c = 1.952 ± 0.0042, k = 0.006368 ± 0.00068, x0 = -293.8 ± 43 | 0.9922 | yes |
| logarithmic | 34 | a = 0.0632 ± 0.0027, b = 1.531 ± 0.016 | 0.9339 | yes |
| power | 38 | a = 1.566 ± 0.013, b = 0.03307 ± 0.0014 | 0.928 | yes |
| linear | 170 | a = 0.0001248 ± 6.3e-06, b = 1.842 ± 0.0036 | 0.6937 | yes |
| exponential | 170 | a = 1.843 ± 0.0035, b = 6.425e-05 ± 3.3e-06 | 0.6856 | yes |
| exponential_area | 290 | a = 1.873 ± 0.0027, b = 4.103e-08 ± 2.5e-09 | 0.4716 | yes |
| constant | 560 | a = 1.899 ± 0.0022 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 13 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 90) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.97 | 1.96 to 1.99 | 81 `c99bae65c224` |
| shifted_power | 3200 | 1.98 | 1.96 to 1.99 | 81 `c99bae65c224` |
| shifted_power | 4800 | 1.98 | 1.96 to 2 | 81 `c99bae65c224` |
| relaxation | 2400 | 1.95 | 1.94 to 1.96 | 82 `2381f5c28d77` |
| relaxation | 3200 | 1.95 | 1.94 to 1.96 | 82 `2381f5c28d77` |
| relaxation | 4800 | 1.95 | 1.94 to 1.96 | 82 `2381f5c28d77` |
| logistic | 2400 | 1.95 | 1.94 to 1.96 | 83 `8be8ad843e99` |
| logistic | 3200 | 1.95 | 1.94 to 1.96 | 83 `8be8ad843e99` |
| logistic | 4800 | 1.95 | 1.94 to 1.96 | 83 `8be8ad843e99` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.03 | 84 `78b8fe1dd971` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.05 | 84 `78b8fe1dd971` |
| logarithmic | 4800 | 2.07 | 2.05 to 2.08 | 84 `78b8fe1dd971` |
| power | 2400 | 2.03 | 2.01 to 2.04 | 85 `2fe0964cbc62` |
| power | 3200 | 2.04 | 2.03 to 2.06 | 85 `2fe0964cbc62` |
| power | 4800 | 2.07 | 2.06 to 2.09 | 85 `2fe0964cbc62` |
| linear | 2400 | 2.14 | 2.12 to 2.17 | 86 `b22c177c639c` |
| linear | 3200 | 2.24 | 2.21 to 2.28 | 86 `b22c177c639c` |
| linear | 4800 | 2.44 | 2.39 to 2.5 | 86 `b22c177c639c` |
| exponential | 2400 | 2.15 | 2.12 to 2.18 | 87 `a5a6156201ee` |
| exponential | 3200 | 2.26 | 2.22 to 2.3 | 87 `a5a6156201ee` |
| exponential | 4800 | 2.51 | 2.44 to 2.58 | 87 `a5a6156201ee` |
| exponential_area | 2400 | 2.37 | 2.31 to 2.44 | 88 `da8f0fc10f07` |
| exponential_area | 3200 | 2.85 | 2.71 to 2.99 | 88 `da8f0fc10f07` |
| exponential_area | 4800 | 4.82 | 4.31 to 5.39 | 88 `da8f0fc10f07` |
| constant | 2400 | 1.9 | 1.9 to 1.9 | 89 `5f043fd73db7` |
| constant | 3200 | 1.9 | 1.9 to 1.9 | 89 `5f043fd73db7` |
| constant | 4800 | 1.9 | 1.9 to 1.9 | 89 `5f043fd73db7` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.0117 | 0 |  |
| 3200 | 100 | 1.98 | 0.0108 | 0 |  |
| 4800 | 100 | 1.99 | 0.00793 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.91 | 3 of 3 |
| relaxation | rejected | 5.8e-06 | 0 of 3 |
| logistic | rejected | 3e-06 | 0 of 3 |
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
| shifted_power | 0 | a = -4.454 ± 1.2, b = -0.675 ± 0.061, c = 2 ± 0.0067 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -4.454 ± 1.2, b = -0.675 ± 0.061, c = 2 ± 0.0067 | yes |
| relaxation | 34 | a = -0.2417 ± 0.011, c = 1.972 ± 0.0027, tau = 245.4 ± 18 | yes |
| logistic | 37 | c = 1.972 ± 0.0027, k = 0.004308 ± 0.00031, x0 = -463.6 ± 43 | yes |
| logarithmic | 140 | a = 0.04459 ± 0.0013, b = 1.634 ± 0.0087 | yes |
| power | 150 | a = 1.656 ± 0.0075, b = 0.02295 ± 0.00069 | yes |
| linear | 600 | a = 2.895e-05 ± 1.1e-06, b = 1.885 ± 0.0021 | yes |
| exponential | 610 | a = 1.886 ± 0.0021, b = 1.468e-05 ± 5.8e-07 | yes |
| exponential_area | 850 | a = 1.903 ± 0.0018, b = 2.492e-09 ± 1.2e-10 | yes |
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

Verdict entry 92 `5f6d35eb9953`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
