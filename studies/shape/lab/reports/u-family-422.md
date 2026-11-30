# How does limit of the reading depend on rows over columns?

**Verdict: none fits**

every candidate's held-out predictions were rejected (p < 0.01).

| | |
| --- | --- |
| Question | `u-family`, ledger entry 422 `4988e6578796` |
| Asked | 2026-11-30T01:26:48+00:00 |
| x, y | rows over columns; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/shape/lab/questions/u-family.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `8558c70d09` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/u-family-422.jsonl` |
| Questions in this ledger | 25 (this was number 25); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.0312 | 1 | 1.88 | ± 0.0022 (given) | 0 |  |
| 0.0442 | 1 | 1.87 | ± 0.00203 (given) | 0 |  |
| 0.0884 | 1 | 1.83 | ± 0.00158 (given) | 0 |  |
| 0.125 | 1 | 1.81 | ± 0.00135 (given) | 0 |  |
| 0.177 | 1 | 1.79 | ± 0.00131 (given) | 0 |  |
| 0.354 | 1 | 1.75 | ± 0.00107 (given) | 0 |  |
| 0.5 | 1 | 1.74 | ± 0.000917 (given) | 0 |  |

## Round 1: none fits

### Fits to 7 settings (log space)

best fit by BIC: power (r2=0.9984); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| power | 0.24 | a = 1.7 ± 0.001, b = -0.02945 ± 0.00032 | 0.9984 | yes |
| logarithmic | 4.8 | a = -0.05287 ± 0.00058, b = 1.698 ± 0.001 | 0.9978 | yes |
| shifted_power | 0 | c = 1.021 ± 0.3, a = 0.6819 ± 0.3, b = -0.06821 ± 0.027 | 0.9986 | yes |
| relaxation | 5.3 | c = 1.732 ± 0.0012, a = 0.1806 ± 0.0024, tau = 0.1444 ± 0.0046 | 0.998 | yes |
| exponential | 1000 | a = 1.85 ± 0.00095, b = -0.1372 ± 0.0016 | 0.8794 | yes |
| linear | 1000 | a = -0.2428 ± 0.0028, b = 1.849 ± 0.00093 | 0.8748 | yes |
| exponential_area | 2200 | a = 1.823 ± 0.00073, b = -0.2173 ± 0.0028 | 0.7356 | yes |
| constant | 8400 | a = 1.782 ± 0.0005 | 0 | yes |
| logistic | 1000 | c = 2121 ± 3.8e+06, k = -0.1373 ± 0.21, x0 = -51.29 ± 13000 | 0.8794 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: rows over columns = 0.25, 0.707, 1, where power, logarithmic, shifted_power, relaxation disagree most.

Can these settings decide between power and logarithmic? Not in expectation: a BIC difference of 3.1 over all 10 settings, against a margin of 10; about 3.2x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 434) started

| Law | rows over columns | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| power | 0.25 | 1.77 | 1.77 to 1.77 | 426 `805cd29b2d79` |
| power | 0.707 | 1.72 | 1.72 to 1.72 | 426 `805cd29b2d79` |
| power | 1 | 1.7 | 1.7 to 1.7 | 426 `805cd29b2d79` |
| logarithmic | 0.25 | 1.77 | 1.77 to 1.77 | 427 `24a1bf391de8` |
| logarithmic | 0.707 | 1.72 | 1.71 to 1.72 | 427 `24a1bf391de8` |
| logarithmic | 1 | 1.7 | 1.7 to 1.7 | 427 `24a1bf391de8` |
| shifted_power | 0.25 | 1.77 | 1.77 to 1.77 | 428 `94adac457e87` |
| shifted_power | 0.707 | 1.72 | 1.72 to 1.72 | 428 `94adac457e87` |
| shifted_power | 1 | 1.7 | 1.7 to 1.71 | 428 `94adac457e87` |
| relaxation | 0.25 | 1.76 | 1.76 to 1.77 | 429 `a2f753e0f442` |
| relaxation | 0.707 | 1.73 | 1.73 to 1.74 | 429 `a2f753e0f442` |
| relaxation | 1 | 1.73 | 1.73 to 1.74 | 429 `a2f753e0f442` |
| exponential | 0.25 | 1.79 | 1.79 to 1.79 | 430 `8451172c0e6f` |
| exponential | 0.707 | 1.68 | 1.68 to 1.68 | 430 `8451172c0e6f` |
| exponential | 1 | 1.61 | 1.61 to 1.62 | 430 `8451172c0e6f` |
| linear | 0.25 | 1.79 | 1.79 to 1.79 | 431 `835aa7231ada` |
| linear | 0.707 | 1.68 | 1.67 to 1.68 | 431 `835aa7231ada` |
| linear | 1 | 1.61 | 1.6 to 1.61 | 431 `835aa7231ada` |
| exponential_area | 0.25 | 1.8 | 1.8 to 1.8 | 432 `86b9f09f6c7d` |
| exponential_area | 0.707 | 1.64 | 1.63 to 1.64 | 432 `86b9f09f6c7d` |
| exponential_area | 1 | 1.47 | 1.46 to 1.47 | 432 `86b9f09f6c7d` |
| constant | 0.25 | 1.78 | 1.78 to 1.78 | 433 `658031ac6e01` |
| constant | 0.707 | 1.78 | 1.78 to 1.78 | 433 `658031ac6e01` |
| constant | 1 | 1.78 | 1.78 to 1.78 | 433 `658031ac6e01` |

### Held-out measurements

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.25 | 1 | 1.77 | ± 0.00121 (given) | 0 |  |
| 0.707 | 1 | 1.73 | ± 0.000889 (given) | 0 |  |
| 1 | 1 | 1.73 | ± 0.000923 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| power | rejected | 0 | 0 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| shifted_power | rejected | 0 | 0 of 3 |
| relaxation | rejected | 3.1e-05 | 1 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | c = 1.727 ± 0.00065, a = 0.1795 ± 0.0021, tau = 0.1625 ± 0.0034 | yes |
| shifted_power | 110 | c = 1.621 ± 0.0091, a = 0.09894 ± 0.0086, b = -0.2893 ± 0.017 | yes |
| power | 380 | a = 1.713 ± 0.00057, b = -0.02534 ± 0.00023 | yes |
| logarithmic | 430 | a = -0.04487 ± 0.00041, b = 1.713 ± 0.00058 | yes |
| exponential | 4000 | a = 1.815 ± 0.00068, b = -0.06367 ± 0.00067 | yes |
| linear | 4100 | a = -0.1106 ± 0.0012, b = 1.814 ± 0.00067 | yes |
| exponential_area | 7000 | a = 1.789 ± 0.00051, b = -0.04761 ± 0.00062 | yes |
| constant | 13000 | a = 1.763 ± 0.00037 | yes |
| logistic | 4000 | c = 2542 ± 4.4e+06, k = -0.06371 ± 0.076, x0 = -113.7 ± 27000 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Verdict entry 436 `419113236c13`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
