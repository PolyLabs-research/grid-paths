# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): a = -3.959 ± 1.8, b = -0.6116 ± 0.12, c = 2.067 ± 0.023.
- Refitted to every measured setting: a = -4.463 ± 1.1, b = -0.6432 ± 0.055, c = 2.06 ± 0.0076.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.99.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `gamma-02`, ledger entry 45 `fdc76444a5f6` |
| Asked | 2026-11-29T17:40:22+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/questions/gamma-02.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `bf2b09ee79`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/gamma-02-45.jsonl` |
| Questions in this ledger | 15 (this was number 3); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.83 | 0.0996 | 0 |  |
| 150 | 100 | 1.89 | 0.0939 | 0 |  |
| 200 | 100 | 1.9 | 0.0763 | 0 |  |
| 300 | 100 | 1.95 | 0.0568 | 0 |  |
| 400 | 100 | 1.96 | 0.0435 | 0 |  |
| 600 | 100 | 1.99 | 0.0367 | 0 |  |
| 800 | 100 | 2 | 0.0292 | 0 |  |
| 1200 | 100 | 2.01 | 0.0239 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9905).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | a = -3.959 ± 1.8, b = -0.6116 ± 0.12, c = 2.067 ± 0.023 | 0.9905 | yes |
| relaxation | 5.9 | a = -0.2842 ± 0.018, c = 2.008 ± 0.005, tau = 195.7 ± 20 | 0.9819 | yes |
| logistic | 6.7 | c = 2.007 ± 0.0049, k = 0.00541 ± 0.00055, x0 = -340.9 ± 45 | 0.9806 | yes |
| logarithmic | 28 | a = 0.07359 ± 0.0029, b = 1.512 ± 0.017 | 0.9458 | yes |
| power | 32 | a = 1.557 ± 0.014, b = 0.03769 ± 0.0015 | 0.9401 | yes |
| linear | 180 | a = 0.0001478 ± 6.7e-06, b = 1.873 ± 0.0038 | 0.7237 | yes |
| exponential | 190 | a = 1.875 ± 0.0037, b = 7.426e-05 ± 3.4e-06 | 0.7145 | yes |
| exponential_area | 330 | a = 1.91 ± 0.0028, b = 4.775e-08 ± 2.6e-09 | 0.4983 | yes |
| constant | 670 | a = 1.941 ± 0.0023 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 19 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 58) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 2.03 | 2.02 to 2.05 | 49 `f5dcf4c533d7` |
| shifted_power | 3200 | 2.04 | 2.02 to 2.06 | 49 `f5dcf4c533d7` |
| shifted_power | 4800 | 2.04 | 2.02 to 2.07 | 49 `f5dcf4c533d7` |
| relaxation | 2400 | 2.01 | 2 to 2.02 | 50 `0d2081db509c` |
| relaxation | 3200 | 2.01 | 2 to 2.02 | 50 `0d2081db509c` |
| relaxation | 4800 | 2.01 | 2 to 2.02 | 50 `0d2081db509c` |
| logistic | 2400 | 2.01 | 2 to 2.02 | 51 `20b319567f70` |
| logistic | 3200 | 2.01 | 2 to 2.02 | 51 `20b319567f70` |
| logistic | 4800 | 2.01 | 2 to 2.02 | 51 `20b319567f70` |
| logarithmic | 2400 | 2.08 | 2.07 to 2.1 | 52 `8fc7c4a4c243` |
| logarithmic | 3200 | 2.11 | 2.09 to 2.12 | 52 `8fc7c4a4c243` |
| logarithmic | 4800 | 2.14 | 2.12 to 2.15 | 52 `8fc7c4a4c243` |
| power | 2400 | 2.09 | 2.08 to 2.1 | 53 `560c5f6f4554` |
| power | 3200 | 2.11 | 2.1 to 2.13 | 53 `560c5f6f4554` |
| power | 4800 | 2.14 | 2.13 to 2.16 | 53 `560c5f6f4554` |
| linear | 2400 | 2.23 | 2.2 to 2.25 | 54 `b80a2e7612f8` |
| linear | 3200 | 2.35 | 2.31 to 2.38 | 54 `b80a2e7612f8` |
| linear | 4800 | 2.58 | 2.53 to 2.64 | 54 `b80a2e7612f8` |
| exponential | 2400 | 2.24 | 2.21 to 2.27 | 55 `97703fe690b5` |
| exponential | 3200 | 2.38 | 2.34 to 2.42 | 55 `97703fe690b5` |
| exponential | 4800 | 2.68 | 2.6 to 2.76 | 55 `97703fe690b5` |
| exponential_area | 2400 | 2.51 | 2.45 to 2.58 | 56 `98632dba687a` |
| exponential_area | 3200 | 3.11 | 2.96 to 3.27 | 56 `98632dba687a` |
| exponential_area | 4800 | 5.74 | 5.11 to 6.44 | 56 `98632dba687a` |
| constant | 2400 | 1.94 | 1.94 to 1.95 | 57 `9c7720fc332e` |
| constant | 3200 | 1.94 | 1.94 to 1.95 | 57 `9c7720fc332e` |
| constant | 4800 | 1.94 | 1.94 to 1.95 | 57 `9c7720fc332e` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 2.03 | 0.0143 | 0 |  |
| 3200 | 100 | 2.03 | 0.0128 | 0 |  |
| 4800 | 100 | 2.04 | 0.00822 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.99 | 3 of 3 |
| relaxation | rejected | 0.00022 | 0 of 3 |
| logistic | rejected | 0.00012 | 0 of 3 |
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
| shifted_power | 0 | a = -4.463 ± 1.1, b = -0.6432 ± 0.055, c = 2.06 ± 0.0076 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | a = -4.463 ± 1.1, b = -0.6432 ± 0.055, c = 2.06 ± 0.0076 | yes |
| relaxation | 30 | a = -0.2662 ± 0.01, c = 2.028 ± 0.0029, tau = 271.7 ± 18 | yes |
| logistic | 32 | c = 2.027 ± 0.0029, k = 0.003902 ± 0.00026, x0 = -492.2 ± 42 | yes |
| logarithmic | 160 | a = 0.05153 ± 0.0014, b = 1.635 ± 0.0091 | yes |
| power | 170 | a = 1.664 ± 0.0078, b = 0.02588 ± 0.00071 | yes |
| linear | 720 | a = 3.34e-05 ± 1.2e-06, b = 1.924 ± 0.0023 | yes |
| exponential | 730 | a = 1.925 ± 0.0022, b = 1.649e-05 ± 6e-07 | yes |
| exponential_area | 1000 | a = 1.946 ± 0.0019, b = 2.784e-09 ± 1.3e-10 | yes |
| constant | 1500 | a = 1.967 ± 0.0017 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | inconclusive | yes |
| without the 2 smallest | shifted_power | found | yes |
| without 100 | shifted_power | inconclusive | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | found | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 60 `627e0efd445e`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
