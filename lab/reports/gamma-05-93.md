# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): a = -7.552 ± 4.1, b = -0.8133 ± 0.13, c = 1.956 ± 0.012.
- Refitted to every measured setting: a = -5.41 ± 1.4, b = -0.7307 ± 0.06, c = 1.966 ± 0.0055.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.87.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `gamma-05`, ledger entry 93 `49b2acded9a7` |
| Asked | 2026-11-29T17:51:57+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/questions/gamma-05.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `bf2b09ee79`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-05-93.jsonl` |
| Questions in this ledger | 15 (this was number 6); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.78 | 0.0982 | 0 |  |
| 150 | 100 | 1.82 | 0.0725 | 0 |  |
| 200 | 100 | 1.86 | 0.064 | 0 |  |
| 300 | 100 | 1.88 | 0.0514 | 0 |  |
| 400 | 100 | 1.9 | 0.0408 | 0 |  |
| 600 | 100 | 1.91 | 0.0298 | 0 |  |
| 800 | 100 | 1.92 | 0.0233 | 0 |  |
| 1200 | 100 | 1.93 | 0.0187 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9912).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -7.552 ± 4.1, b = -0.8133 ± 0.13, c = 1.956 ± 0.012 | 0.9912 | yes |
| relaxation | 5.1 | a = -0.2773 ± 0.022, c = 1.924 ± 0.0038, tau = 150.4 ± 15 | 0.9831 | yes |
| logistic | 5.7 | c = 1.924 ± 0.0037, k = 0.007011 ± 0.00071, x0 = -261 ± 38 | 0.9821 | yes |
| logarithmic | 45 | a = 0.06066 ± 0.0025, b = 1.522 ± 0.015 | 0.9159 | yes |
| power | 49 | a = 1.555 ± 0.012, b = 0.03213 ± 0.0014 | 0.9099 | yes |
| linear | 200 | a = 0.0001191 ± 5.8e-06, b = 1.82 ± 0.0033 | 0.6739 | yes |
| exponential | 200 | a = 1.822 ± 0.0033, b = 6.215e-05 ± 3.1e-06 | 0.6663 | yes |
| exponential_area | 330 | a = 1.85 ± 0.0025, b = 3.969e-08 ± 2.4e-09 | 0.4585 | yes |
| constant | 610 | a = 1.876 ± 0.002 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 13 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 106) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.94 | 1.93 to 1.96 | 97 `b478a406f9e3` |
| shifted_power | 3200 | 1.95 | 1.93 to 1.96 | 97 `b478a406f9e3` |
| shifted_power | 4800 | 1.95 | 1.93 to 1.96 | 97 `b478a406f9e3` |
| relaxation | 2400 | 1.92 | 1.92 to 1.93 | 98 `12ae36abf2f8` |
| relaxation | 3200 | 1.92 | 1.92 to 1.93 | 98 `12ae36abf2f8` |
| relaxation | 4800 | 1.92 | 1.92 to 1.93 | 98 `12ae36abf2f8` |
| logistic | 2400 | 1.92 | 1.92 to 1.93 | 99 `a52316610307` |
| logistic | 3200 | 1.92 | 1.92 to 1.93 | 99 `a52316610307` |
| logistic | 4800 | 1.92 | 1.92 to 1.93 | 99 `a52316610307` |
| logarithmic | 2400 | 1.99 | 1.98 to 2 | 100 `e3ad3d2d4d3f` |
| logarithmic | 3200 | 2.01 | 2 to 2.02 | 100 `e3ad3d2d4d3f` |
| logarithmic | 4800 | 2.04 | 2.02 to 2.05 | 100 `e3ad3d2d4d3f` |
| power | 2400 | 2 | 1.99 to 2.01 | 101 `feff8c587047` |
| power | 3200 | 2.01 | 2 to 2.03 | 101 `feff8c587047` |
| power | 4800 | 2.04 | 2.03 to 2.06 | 101 `feff8c587047` |
| linear | 2400 | 2.11 | 2.08 to 2.13 | 102 `c0deefefd9a8` |
| linear | 3200 | 2.2 | 2.17 to 2.23 | 102 `c0deefefd9a8` |
| linear | 4800 | 2.39 | 2.34 to 2.44 | 102 `c0deefefd9a8` |
| exponential | 2400 | 2.12 | 2.09 to 2.14 | 103 `97027df3c38a` |
| exponential | 3200 | 2.22 | 2.19 to 2.26 | 103 `97027df3c38a` |
| exponential | 4800 | 2.46 | 2.39 to 2.52 | 103 `97027df3c38a` |
| exponential_area | 2400 | 2.33 | 2.27 to 2.38 | 104 `6e80add9a233` |
| exponential_area | 3200 | 2.78 | 2.65 to 2.91 | 104 `6e80add9a233` |
| exponential_area | 4800 | 4.62 | 4.16 to 5.13 | 104 `6e80add9a233` |
| constant | 2400 | 1.88 | 1.87 to 1.88 | 105 `1b9b6d98c9d1` |
| constant | 3200 | 1.88 | 1.87 to 1.88 | 105 `1b9b6d98c9d1` |
| constant | 4800 | 1.88 | 1.87 to 1.88 | 105 `1b9b6d98c9d1` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.95 | 0.0137 | 0 |  |
| 3200 | 100 | 1.95 | 0.00942 | 0 |  |
| 4800 | 100 | 1.96 | 0.00748 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.87 | 3 of 3 |
| relaxation | rejected | 1.2e-06 | 0 of 3 |
| logistic | rejected | 5.7e-07 | 0 of 3 |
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
| shifted_power | 0 | a = -5.41 ± 1.4, b = -0.7307 ± 0.06, c = 1.966 ± 0.0055 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -5.41 ± 1.4, b = -0.7307 ± 0.06, c = 1.966 ± 0.0055 | yes |
| relaxation | 41 | a = -0.2414 ± 0.011, c = 1.943 ± 0.0024, tau = 222.9 ± 16 | yes |
| logistic | 44 | c = 1.942 ± 0.0024, k = 0.004737 ± 0.00033, x0 = -418.8 ± 38 | yes |
| logarithmic | 170 | a = 0.04212 ± 0.0012, b = 1.625 ± 0.008 | yes |
| power | 180 | a = 1.645 ± 0.007, b = 0.02197 ± 0.00065 | yes |
| linear | 670 | a = 2.71e-05 ± 1.1e-06, b = 1.862 ± 0.002 | yes |
| exponential | 670 | a = 1.863 ± 0.002, b = 1.394e-05 ± 5.4e-07 | yes |
| exponential_area | 930 | a = 1.879 ± 0.0017, b = 2.361e-09 ± 1.2e-10 | yes |
| constant | 1300 | a = 1.896 ± 0.0015 | yes |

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

Verdict entry 108 `ed8a24bce66f`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
