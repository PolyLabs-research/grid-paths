# How does limit of the reading depend on shape of the gamma numbers?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 1.51 ± 0.15, a = 0.4873 ± 0.15, b = -0.1721 ± 0.06.
- Refitted to every measured setting: c = 1.684 ± 0.024, a = 0.3089 ± 0.025, b = -0.2837 ± 0.032.
- Held out: 2 of 3 settings inside the 95% band; joint test p = 0.24.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `gamma-family`, ledger entry 266 `34688c706eab` |
| Asked | 2026-11-29T18:24:56+00:00 |
| x, y | shape of the gamma numbers; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/questions/gamma-family.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `b72c126c64` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-family-266.jsonl` |
| Questions in this ledger | 16 (this was number 16); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| shape of the gamma numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.354 | 1 | 2.09 | ± 0.0101 (given) | 0 |  |
| 0.5 | 1 | 2.06 | ± 0.0076 (given) | 0 |  |
| 1 | 1 | 2 | ± 0.00668 (given) | 0 |  |
| 1.41 | 1 | 1.97 | ± 0.00548 (given) | 0 |  |
| 2 | 1 | 1.94 | ± 0.00541 (given) | 0 |  |
| 4 | 1 | 1.9 | ± 0.00581 (given) | 0 |  |
| 5.66 | 1 | 1.87 | ± 0.00481 (given) | 0 |  |
| 8 | 1 | 1.85 | ± 0.00369 (given) | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: power (r2=0.9958); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| power | 2.7 | a = 1.999 ± 0.0029, b = -0.03818 ± 0.001 | 0.9958 | yes |
| logarithmic | 5.7 | a = -0.07398 ± 0.002, b = 2 ± 0.0029 | 0.9936 | yes |
| shifted_power | 0 | c = 1.51 ± 0.15, a = 0.4873 ± 0.15, b = -0.1721 ± 0.06 | 0.9992 | yes |
| relaxation | 18 | c = 1.854 ± 0.0037, a = 0.27 ± 0.0095, tau = 1.764 ± 0.13 | 0.9859 | yes |
| exponential | 210 | a = 2.019 ± 0.0035, b = -0.01198 ± 0.00035 | 0.8475 | yes |
| linear | 220 | a = -0.02278 ± 0.00067, b = 2.016 ± 0.0034 | 0.841 | yes |
| exponential_area | 410 | a = 1.982 ± 0.0028, b = -0.001216 ± 3.9e-05 | 0.697 | yes |
| constant | 1400 | a = 1.925 ± 0.002 | 0 | yes |
| logistic | 210 | c = 4775 ± 3.2e+07, k = -0.01199 ± 0.032, x0 = -648.1 ± 550000 | 0.8475 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: shape of the gamma numbers = 16, 22.6, 32, where power, logarithmic, shifted_power disagree most.

Can these settings decide between power and logarithmic? Not in expectation: a BIC difference of 1.9 over all 11 settings, against a margin of 10; about 5.3x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 278) started

| Law | shape of the gamma numbers | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| power | 16 | 1.8 | 1.79 to 1.81 | 270 `3247d912b699` |
| power | 22.6 | 1.77 | 1.77 to 1.78 | 270 `3247d912b699` |
| power | 32 | 1.75 | 1.74 to 1.76 | 270 `3247d912b699` |
| logarithmic | 16 | 1.79 | 1.79 to 1.8 | 271 `eed8de856f47` |
| logarithmic | 22.6 | 1.77 | 1.76 to 1.78 | 271 `eed8de856f47` |
| logarithmic | 32 | 1.74 | 1.73 to 1.75 | 271 `eed8de856f47` |
| shifted_power | 16 | 1.81 | 1.8 to 1.83 | 272 `b77c5ae0661a` |
| shifted_power | 22.6 | 1.79 | 1.78 to 1.81 | 272 `b77c5ae0661a` |
| shifted_power | 32 | 1.78 | 1.76 to 1.8 | 272 `b77c5ae0661a` |
| relaxation | 16 | 1.85 | 1.85 to 1.86 | 273 `c56466b697b9` |
| relaxation | 22.6 | 1.85 | 1.85 to 1.86 | 273 `c56466b697b9` |
| relaxation | 32 | 1.85 | 1.85 to 1.86 | 273 `c56466b697b9` |
| exponential | 16 | 1.67 | 1.65 to 1.68 | 274 `10dabe8d5ae4` |
| exponential | 22.6 | 1.54 | 1.52 to 1.56 | 274 `10dabe8d5ae4` |
| exponential | 32 | 1.38 | 1.35 to 1.4 | 274 `10dabe8d5ae4` |
| linear | 16 | 1.65 | 1.64 to 1.67 | 275 `d9c2651bb9c2` |
| linear | 22.6 | 1.5 | 1.48 to 1.53 | 275 `d9c2651bb9c2` |
| linear | 32 | 1.29 | 1.25 to 1.32 | 275 `d9c2651bb9c2` |
| exponential_area | 16 | 1.45 | 1.43 to 1.48 | 276 `db25287038e8` |
| exponential_area | 22.6 | 1.06 | 1.02 to 1.1 | 276 `db25287038e8` |
| exponential_area | 32 | 0.571 | 0.528 to 0.616 | 276 `db25287038e8` |
| constant | 16 | 1.92 | 1.92 to 1.93 | 277 `67e8a5d30605` |
| constant | 22.6 | 1.92 | 1.92 to 1.93 | 277 `67e8a5d30605` |
| constant | 32 | 1.92 | 1.92 to 1.93 | 277 `67e8a5d30605` |

### Held-out measurements

| shape of the gamma numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 16 | 1 | 1.83 | ± 0.00519 (given) | 0 |  |
| 22.6 | 1 | 1.81 | ± 0.00528 (given) | 0 |  |
| 32 | 1 | 1.8 | ± 0.00447 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| power | rejected | 0 | 0 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| shifted_power | consistent | 0.24 | 2 of 3 |
| relaxation | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | c = 1.684 ± 0.024, a = 0.3089 ± 0.025, b = -0.2837 ± 0.032 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 1.684 ± 0.024, a = 0.3089 ± 0.025, b = -0.2837 ± 0.032 | yes |
| power | 64 | a = 1.992 ± 0.0027, b = -0.03184 ± 0.00066 | yes |
| relaxation | 66 | c = 1.818 ± 0.0028, a = 0.2589 ± 0.0061, tau = 3.246 ± 0.18 | yes |
| logarithmic | 81 | a = -0.0601 ± 0.0013, b = 1.991 ± 0.0027 | yes |
| exponential | 940 | a = 1.952 ± 0.0023, b = -0.00316 ± 8.3e-05 | yes |
| linear | 960 | a = -0.005774 ± 0.00015, b = 1.95 ± 0.0023 | yes |
| exponential_area | 1500 | a = 1.922 ± 0.0019, b = -7.832e-05 ± 2.6e-06 | yes |
| constant | 2400 | a = 1.891 ± 0.0016 | yes |
| logistic | 940 | c = 4683 ± 2.3e+07, k = -0.003161 ± 0.0063, x0 = -2462 ± 1.6e+06 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | found | yes |
| without the 2 smallest | shifted_power | found | yes |
| without 0.353553 | shifted_power | found | yes |
| without 0.5 | shifted_power | found | yes |
| without 1 | shifted_power | found | yes |
| without 1.41421 | shifted_power | found | yes |
| without 2 | shifted_power | found | yes |
| without 4 | shifted_power | found | yes |
| without 5.65685 | shifted_power | found | yes |
| without 8 | shifted_power | found | yes |

Verdict entry 280 `095a0dd59ae8`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
