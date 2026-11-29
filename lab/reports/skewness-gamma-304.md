# How does limit of the reading depend on skewness of the numbers?

**Verdict: inconclusive** (leading: logistic)

logistic leads, but 2 rival(s) that also passed are too close to rule out on all the data (BIC relaxation +0.2, shifted_power +4.0).

| | |
| --- | --- |
| Question | `skewness-gamma`, ledger entry 304 `3eb49e73d7c6` |
| Asked | 2026-11-29T19:35:21+00:00 |
| x, y | skewness of the numbers; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/questions/skewness-gamma.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `330d1e27ed` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/skewness-gamma-304.jsonl` |
| Questions in this ledger | 18 (this was number 18); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| skewness of the numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.354 | 1 | 1.8 | ± 0.00447 (given) | 0 |  |
| 0.42 | 1 | 1.81 | ± 0.00528 (given) | 0 |  |
| 0.595 | 1 | 1.84 | ± 0.00499 (given) | 0 |  |
| 0.707 | 1 | 1.85 | ± 0.00369 (given) | 0 |  |
| 0.841 | 1 | 1.87 | ± 0.00481 (given) | 0 |  |
| 1.19 | 1 | 1.92 | ± 0.00636 (given) | 0 |  |
| 1.41 | 1 | 1.94 | ± 0.00541 (given) | 0 |  |
| 1.68 | 1 | 1.97 | ± 0.00548 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 8 settings (log space)

best fit by BIC: linear (r2=0.9945); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| linear | 1.2 | a = 0.125 ± 0.0041, b = 1.762 ± 0.0038 | 0.9945 | yes |
| exponential | 2.7 | a = 1.766 ± 0.0036, b = 0.06617 ± 0.0021 | 0.993 | yes |
| logistic | 0 | c = 2.223 ± 0.15, k = 0.4416 ± 0.17, x0 = -2.943 ± 0.49 | 0.9979 | yes |
| relaxation | 0.054 | c = 2.299 ± 0.23, a = -0.5529 ± 0.22, tau = 3.282 ± 1.9 | 0.9979 | yes |
| shifted_power | 0.43 | c = 1.728 ± 0.027, a = 0.1624 ± 0.029, b = 0.7539 ± 0.15 | 0.9975 | yes |
| power | 24 | a = 1.898 ± 0.002, b = 0.05585 ± 0.0018 | 0.9704 | yes |
| logarithmic | 29 | a = 0.1039 ± 0.0034, b = 1.899 ± 0.002 | 0.9658 | yes |
| exponential_area | 58 | a = 1.815 ± 0.0024, b = 0.03142 ± 0.0011 | 0.9354 | yes |
| constant | 950 | a = 1.869 ± 0.0017 | 0 | yes |

Held-out settings chosen: skewness of the numbers = 2.38, 2.83, 3.36, where linear, exponential, logistic, relaxation, shifted_power disagree most.

Can these settings decide between linear and exponential? Not in expectation: a BIC difference of 3.5 over all 11 settings, against a margin of 10; about 2.8x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 317) started

| Law | skewness of the numbers | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| linear | 2.38 | 2.06 | 2.05 to 2.07 | 308 `6eae6a38a137` |
| linear | 2.83 | 2.12 | 2.1 to 2.13 | 308 `6eae6a38a137` |
| linear | 3.36 | 2.18 | 2.16 to 2.2 | 308 `6eae6a38a137` |
| exponential | 2.38 | 2.07 | 2.05 to 2.08 | 309 `5f85a6d72463` |
| exponential | 2.83 | 2.13 | 2.11 to 2.15 | 309 `5f85a6d72463` |
| exponential | 3.36 | 2.21 | 2.18 to 2.23 | 309 `5f85a6d72463` |
| logistic | 2.38 | 2.03 | 2 to 2.06 | 310 `6752ea3d213c` |
| logistic | 2.83 | 2.06 | 2.01 to 2.11 | 310 `6752ea3d213c` |
| logistic | 3.36 | 2.09 | 2.02 to 2.17 | 310 `6752ea3d213c` |
| relaxation | 2.38 | 2.03 | 2 to 2.06 | 311 `f18675cf290f` |
| relaxation | 2.83 | 2.07 | 2.02 to 2.12 | 311 `f18675cf290f` |
| relaxation | 3.36 | 2.1 | 2.03 to 2.18 | 311 `f18675cf290f` |
| shifted_power | 2.38 | 2.04 | 2.02 to 2.07 | 312 `0069d5ef53b4` |
| shifted_power | 2.83 | 2.08 | 2.05 to 2.12 | 312 `0069d5ef53b4` |
| shifted_power | 3.36 | 2.13 | 2.08 to 2.19 | 312 `0069d5ef53b4` |
| power | 2.38 | 1.99 | 1.98 to 2 | 313 `2c02a89e1d04` |
| power | 2.83 | 2.01 | 2 to 2.02 | 313 `2c02a89e1d04` |
| power | 3.36 | 2.03 | 2.02 to 2.04 | 313 `2c02a89e1d04` |
| logarithmic | 2.38 | 1.99 | 1.98 to 2 | 314 `64fc519a9668` |
| logarithmic | 2.83 | 2.01 | 2 to 2.02 | 314 `64fc519a9668` |
| logarithmic | 3.36 | 2.02 | 2.01 to 2.04 | 314 `64fc519a9668` |
| exponential_area | 2.38 | 2.17 | 2.15 to 2.19 | 315 `49086f233628` |
| exponential_area | 2.83 | 2.33 | 2.3 to 2.37 | 315 `49086f233628` |
| exponential_area | 3.36 | 2.59 | 2.54 to 2.65 | 315 `49086f233628` |
| constant | 2.38 | 1.87 | 1.87 to 1.87 | 316 `6cc04516a9dd` |
| constant | 2.83 | 1.87 | 1.87 to 1.87 | 316 `6cc04516a9dd` |
| constant | 3.36 | 1.87 | 1.87 to 1.87 | 316 `6cc04516a9dd` |

### Held-out measurements

| skewness of the numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2.38 | 1 | 2.04 | ± 0.0088 (given) | 0 |  |
| 2.83 | 1 | 2.06 | ± 0.0076 (given) | 0 |  |
| 3.36 | 1 | 2.09 | ± 0.0101 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| linear | rejected | 8.4e-10 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| logistic | consistent | 0.91 | 3 of 3 |
| relaxation | consistent | 0.87 | 3 of 3 |
| shifted_power | consistent | 0.32 | 3 of 3 |
| power | rejected | 2.4e-10 | 0 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| logistic | 0 | c = 2.216 ± 0.036, k = 0.4522 ± 0.053, x0 = -2.901 ± 0.21 |
| relaxation | 0.25 | c = 2.255 ± 0.048, a = -0.5121 ± 0.043, tau = 2.92 ± 0.45 |
| shifted_power | 3.7 | c = 1.687 ± 0.024, a = 0.206 ± 0.026, b = 0.5753 ± 0.063 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| logistic | 0 | c = 2.216 ± 0.036, k = 0.4522 ± 0.053, x0 = -2.901 ± 0.21 | yes |
| relaxation | 0.25 | c = 2.255 ± 0.048, a = -0.5121 ± 0.043, tau = 2.92 ± 0.45 | yes |
| shifted_power | 3.7 | c = 1.687 ± 0.024, a = 0.206 ± 0.026, b = 0.5753 ± 0.063 | yes |
| linear | 45 | a = 0.1045 ± 0.0022, b = 1.778 ± 0.0028 | yes |
| exponential | 61 | a = 1.783 ± 0.0027, b = 0.05335 ± 0.0011 | yes |
| power | 71 | a = 1.906 ± 0.0017, b = 0.06449 ± 0.0013 | yes |
| logarithmic | 90 | a = 0.1218 ± 0.0026, b = 1.907 ± 0.0017 | yes |
| exponential_area | 400 | a = 1.842 ± 0.0019, b = 0.01457 ± 0.00033 | yes |
| constant | 2400 | a = 1.892 ± 0.0016 | yes |

Verdict entry 319 `03f60cf6044b`.

## Round 2: inconclusive

### Fits to 11 settings (log space)

best fit by BIC: logistic (r2=0.9989).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logistic | 0 | c = 2.216 ± 0.036, k = 0.4522 ± 0.053, x0 = -2.901 ± 0.21 | 0.9989 | yes |
| relaxation | 0.25 | c = 2.255 ± 0.048, a = -0.5121 ± 0.043, tau = 2.92 ± 0.45 | 0.9988 | yes |
| shifted_power | 3.7 | c = 1.687 ± 0.024, a = 0.206 ± 0.026, b = 0.5753 ± 0.063 | 0.9974 | yes |
| linear | 45 | a = 0.1045 ± 0.0022, b = 1.778 ± 0.0028 | 0.9791 | yes |
| exponential | 61 | a = 1.783 ± 0.0027, b = 0.05335 ± 0.0011 | 0.9722 | yes |
| power | 71 | a = 1.906 ± 0.0017, b = 0.06449 ± 0.0013 | 0.9681 | yes |
| logarithmic | 90 | a = 0.1218 ± 0.0026, b = 1.907 ± 0.0017 | 0.9603 | yes |
| exponential_area | 400 | a = 1.842 ± 0.0019, b = 0.01457 ± 0.00033 | 0.832 | yes |
| constant | 2400 | a = 1.892 ± 0.0016 | 0 | yes |

Held-out settings chosen: skewness of the numbers = 0.5, 1, 2, where logistic, relaxation, shifted_power disagree most.

Can these settings decide between logistic and relaxation? Not in expectation: a BIC difference of 0.052 over all 14 settings, against a margin of 10; about 190x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 330) started

| Law | skewness of the numbers | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logistic | 0.5 | 1.82 | 1.82 to 1.83 | 321 `aca461675ed4` |
| logistic | 1 | 1.89 | 1.89 to 1.9 | 321 `aca461675ed4` |
| logistic | 2 | 2 | 1.99 to 2 | 321 `aca461675ed4` |
| relaxation | 0.5 | 1.82 | 1.82 to 1.83 | 322 `1f11dbbc88ce` |
| relaxation | 1 | 1.89 | 1.89 to 1.9 | 322 `1f11dbbc88ce` |
| relaxation | 2 | 2 | 1.99 to 2 | 322 `1f11dbbc88ce` |
| shifted_power | 0.5 | 1.82 | 1.82 to 1.83 | 323 `75f400868987` |
| shifted_power | 1 | 1.89 | 1.89 to 1.9 | 323 `75f400868987` |
| shifted_power | 2 | 1.99 | 1.99 to 2 | 323 `75f400868987` |
| linear | 0.5 | 1.83 | 1.83 to 1.83 | 324 `8ab505983661` |
| linear | 1 | 1.88 | 1.88 to 1.89 | 324 `8ab505983661` |
| linear | 2 | 1.99 | 1.98 to 1.99 | 324 `8ab505983661` |
| exponential | 0.5 | 1.83 | 1.83 to 1.84 | 325 `8e8480058370` |
| exponential | 1 | 1.88 | 1.88 to 1.88 | 325 `8e8480058370` |
| exponential | 2 | 1.98 | 1.98 to 1.99 | 325 `8e8480058370` |
| power | 0.5 | 1.82 | 1.82 to 1.83 | 326 `34419da95c75` |
| power | 1 | 1.91 | 1.9 to 1.91 | 326 `34419da95c75` |
| power | 2 | 1.99 | 1.99 to 2 | 326 `34419da95c75` |
| logarithmic | 0.5 | 1.82 | 1.82 to 1.83 | 327 `d9dbd3515a9b` |
| logarithmic | 1 | 1.91 | 1.9 to 1.91 | 327 `d9dbd3515a9b` |
| logarithmic | 2 | 1.99 | 1.99 to 2 | 327 `d9dbd3515a9b` |
| exponential_area | 0.5 | 1.85 | 1.85 to 1.85 | 328 `83a712073a53` |
| exponential_area | 1 | 1.87 | 1.87 to 1.87 | 328 `83a712073a53` |
| exponential_area | 2 | 1.95 | 1.95 to 1.96 | 328 `83a712073a53` |
| constant | 0.5 | 1.89 | 1.89 to 1.9 | 329 `1915513f93e4` |
| constant | 1 | 1.89 | 1.89 to 1.9 | 329 `1915513f93e4` |
| constant | 2 | 1.89 | 1.89 to 1.9 | 329 `1915513f93e4` |

### Held-out measurements

| skewness of the numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.5 | 1 | 1.83 | ± 0.00519 (given) | 0 |  |
| 1 | 1 | 1.9 | ± 0.00581 (given) | 0 |  |
| 2 | 1 | 2 | ± 0.00668 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logistic | consistent | 0.84 | 3 of 3 |
| relaxation | consistent | 0.85 | 3 of 3 |
| shifted_power | consistent | 0.77 | 3 of 3 |
| linear | consistent | 0.026 | 2 of 3 |
| exponential | rejected | 0.0063 | 1 of 3 |
| power | consistent | 0.28 | 3 of 3 |
| logarithmic | consistent | 0.18 | 3 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 1 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| logistic | 0 | c = 2.21 ± 0.033, k = 0.4613 ± 0.051, x0 = -2.868 ± 0.2 |
| relaxation | 0.22 | c = 2.248 ± 0.044, a = -0.5052 ± 0.04, tau = 2.844 ± 0.41 |
| shifted_power | 4 | c = 1.682 ± 0.024, a = 0.2117 ± 0.025, b = 0.5636 ± 0.06 |
| linear | 53 | a = 0.106 ± 0.0021, b = 1.778 ± 0.0026 |
| power | 74 | a = 1.906 ± 0.0015, b = 0.06456 ± 0.0012 |
| logarithmic | 93 | a = 0.122 ± 0.0024, b = 1.907 ± 0.0015 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| logistic | 0 | c = 2.21 ± 0.033, k = 0.4613 ± 0.051, x0 = -2.868 ± 0.2 | yes |
| relaxation | 0.22 | c = 2.248 ± 0.044, a = -0.5052 ± 0.04, tau = 2.844 ± 0.41 | yes |
| shifted_power | 4 | c = 1.682 ± 0.024, a = 0.2117 ± 0.025, b = 0.5636 ± 0.06 | yes |
| linear | 53 | a = 0.106 ± 0.0021, b = 1.778 ± 0.0026 | yes |
| exponential | 73 | a = 1.783 ± 0.0025, b = 0.05417 ± 0.001 | yes |
| power | 74 | a = 1.906 ± 0.0015, b = 0.06456 ± 0.0012 | yes |
| logarithmic | 93 | a = 0.122 ± 0.0024, b = 1.907 ± 0.0015 | yes |
| exponential_area | 480 | a = 1.843 ± 0.0018, b = 0.01515 ± 0.00031 | yes |
| constant | 2800 | a = 1.893 ± 0.0015 | yes |

Verdict entry 332 `2de2fd74a5b7`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
