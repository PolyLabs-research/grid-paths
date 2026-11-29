# How does limit of the reading depend on q?

**Verdict: inconclusive** (leading: linear)

linear leads, but 4 rival(s) that also passed are too close to rule out on all the data (BIC exponential +0.1, power +4.2, logarithmic +4.5, exponential_area +8.7).

| | |
| --- | --- |
| Question | `geometric-family-planted`, ledger entry 186 `88885daf152c` |
| Asked | 2026-11-29T17:26:58+00:00 |
| x, y | q; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-family-planted.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-family-planted-186.jsonl` |
| Questions in this ledger | 12 (this was number 12); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| q | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 1 | 2 | ± 0.00714 (given) | 0 |  |
| 0.2 | 1 | 2.03 | ± 0.00884 (given) | 0 |  |
| 0.4 | 1 | 2.04 | ± 0.00783 (given) | 0 |  |
| 0.5 | 1 | 2.06 | ± 0.00911 (given) | 0 |  |
| 0.6 | 1 | 2.06 | ± 0.00616 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 5 settings (log space)

best fit by BIC: logarithmic (r2=0.9787).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logarithmic | 0 | a = 0.03086 ± 0.0048, b = 2.075 ± 0.0066 | 0.9787 | yes |
| power | 0.014 | a = 2.075 ± 0.0067, b = 0.01519 ± 0.0024 | 0.9784 | yes |
| linear | 2.5 | a = 0.106 ± 0.017, b = 1.998 ± 0.0073 | 0.9177 | yes |
| exponential | 2.6 | a = 1.999 ± 0.0072, b = 0.05199 ± 0.0084 | 0.9162 | yes |
| exponential_area | 6.9 | a = 2.013 ± 0.0055, b = 0.06832 ± 0.012 | 0.8107 | yes |
| constant | 39 | a = 2.039 ± 0.0034 | 0 | yes |

Held-out settings chosen: q = 0.7, 0.8, 0.9, where logarithmic, power, linear, exponential, exponential_area disagree most.

Can these settings decide between logarithmic and power? Not in expectation: a BIC difference of 0.0013 over all 8 settings, against a margin of 10; about 7800x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 196) started

| Law | q | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logarithmic | 0.7 | 2.06 | 2.05 to 2.07 | 190 `1f031829898d` |
| logarithmic | 0.8 | 2.07 | 2.06 to 2.08 | 190 `1f031829898d` |
| logarithmic | 0.9 | 2.07 | 2.06 to 2.08 | 190 `1f031829898d` |
| power | 0.7 | 2.06 | 2.05 to 2.07 | 191 `80303209797a` |
| power | 0.8 | 2.07 | 2.06 to 2.08 | 191 `80303209797a` |
| power | 0.9 | 2.07 | 2.06 to 2.08 | 191 `80303209797a` |
| linear | 0.7 | 2.07 | 2.06 to 2.09 | 192 `d05b1a4a663a` |
| linear | 0.8 | 2.08 | 2.07 to 2.1 | 192 `d05b1a4a663a` |
| linear | 0.9 | 2.09 | 2.07 to 2.11 | 192 `d05b1a4a663a` |
| exponential | 0.7 | 2.07 | 2.06 to 2.09 | 193 `579cf2790036` |
| exponential | 0.8 | 2.08 | 2.07 to 2.1 | 193 `579cf2790036` |
| exponential | 0.9 | 2.09 | 2.08 to 2.11 | 193 `579cf2790036` |
| exponential_area | 0.7 | 2.08 | 2.07 to 2.1 | 194 `168d36a7e6a1` |
| exponential_area | 0.8 | 2.1 | 2.08 to 2.13 | 194 `168d36a7e6a1` |
| exponential_area | 0.9 | 2.13 | 2.1 to 2.16 | 194 `168d36a7e6a1` |
| constant | 0.7 | 2.04 | 2.03 to 2.05 | 195 `00ac01eb3450` |
| constant | 0.8 | 2.04 | 2.03 to 2.05 | 195 `00ac01eb3450` |
| constant | 0.9 | 2.04 | 2.03 to 2.05 | 195 `00ac01eb3450` |

### Held-out measurements

| q | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.7 | 1 | 2.08 | ± 0.0083 (given) | 0 |  |
| 0.8 | 1 | 2.08 | ± 0.00635 (given) | 0 |  |
| 0.9 | 1 | 2.09 | ± 0.00754 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logarithmic | consistent | 0.1 | 2 of 3 |
| power | consistent | 0.11 | 2 of 3 |
| linear | consistent | 0.93 | 3 of 3 |
| exponential | consistent | 0.93 | 3 of 3 |
| exponential_area | consistent | 0.2 | 3 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| linear | 0 | a = 0.1057 ± 0.01, b = 1.998 ± 0.0061 |
| exponential | 0.07 | a = 1.999 ± 0.006, b = 0.05152 ± 0.0049 |
| power | 3.1 | a = 2.087 ± 0.004, b = 0.01875 ± 0.0018 |
| logarithmic | 3.3 | a = 0.03819 ± 0.0036, b = 2.087 ± 0.0039 |
| exponential_area | 8.6 | a = 2.02 ± 0.0045, b = 0.04867 ± 0.0048 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| linear | 0 | a = 0.1057 ± 0.01, b = 1.998 ± 0.0061 | yes |
| exponential | 0.07 | a = 1.999 ± 0.006, b = 0.05152 ± 0.0049 | yes |
| power | 3.1 | a = 2.087 ± 0.004, b = 0.01875 ± 0.0018 | yes |
| logarithmic | 3.3 | a = 0.03819 ± 0.0036, b = 2.087 ± 0.0039 | yes |
| exponential_area | 8.6 | a = 2.02 ± 0.0045, b = 0.04867 ± 0.0048 | yes |
| constant | 110 | a = 2.057 ± 0.0026 | yes |

Verdict entry 198 `c20c63baead4`.

## Round 2: inconclusive

### Fits to 8 settings (log space)

best fit by BIC: linear (r2=0.9666).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| linear | 0 | a = 0.1057 ± 0.01, b = 1.998 ± 0.0061 | 0.9666 | yes |
| exponential | 0.07 | a = 1.999 ± 0.006, b = 0.05152 ± 0.0049 | 0.966 | yes |
| power | 3.1 | a = 2.087 ± 0.004, b = 0.01875 ± 0.0018 | 0.9399 | yes |
| logarithmic | 3.3 | a = 0.03819 ± 0.0036, b = 2.087 ± 0.0039 | 0.9382 | yes |
| exponential_area | 8.6 | a = 2.02 ± 0.0045, b = 0.04867 ± 0.0048 | 0.8919 | yes |
| constant | 110 | a = 2.057 ± 0.0026 | 0 | yes |

Held-out settings chosen: q = 0.3, where linear, exponential, power, logarithmic, exponential_area disagree most.

Can these settings decide between linear and exponential? Not in expectation: a BIC difference of 0.0041 over all 9 settings, against a margin of 10; about 2400x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 206) started

| Law | q | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| linear | 0.3 | 2.03 | 2.02 to 2.04 | 200 `bd436397c714` |
| exponential | 0.3 | 2.03 | 2.02 to 2.04 | 201 `0d74373daa4d` |
| power | 0.3 | 2.04 | 2.03 to 2.05 | 202 `0d3f72fc3730` |
| logarithmic | 0.3 | 2.04 | 2.03 to 2.05 | 203 `04a0618a9250` |
| exponential_area | 0.3 | 2.03 | 2.02 to 2.04 | 204 `7bb731883abe` |
| constant | 0.3 | 2.06 | 2.05 to 2.06 | 205 `2055b2c87afa` |

### Held-out measurements

| q | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.3 | 1 | 2.03 | ± 0.00717 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| linear | consistent | 0.83 | 1 of 1 |
| exponential | consistent | 0.82 | 1 of 1 |
| power | consistent | 0.27 | 1 of 1 |
| logarithmic | consistent | 0.26 | 1 of 1 |
| exponential_area | consistent | 0.67 | 1 of 1 |
| constant | rejected | 0.0012 | 0 of 1 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| linear | 0 | a = 0.1051 ± 0.0095, b = 1.999 ± 0.0055 |
| exponential | 0.074 | a = 2 ± 0.0054, b = 0.05118 ± 0.0046 |
| power | 4.2 | a = 2.087 ± 0.004, b = 0.01914 ± 0.0018 |
| logarithmic | 4.5 | a = 0.03897 ± 0.0036, b = 2.086 ± 0.0039 |
| exponential_area | 8.7 | a = 2.02 ± 0.004, b = 0.04796 ± 0.0045 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| linear | 0 | a = 0.1051 ± 0.0095, b = 1.999 ± 0.0055 | yes |
| exponential | 0.074 | a = 2 ± 0.0054, b = 0.05118 ± 0.0046 | yes |
| power | 4.2 | a = 2.087 ± 0.004, b = 0.01914 ± 0.0018 | yes |
| logarithmic | 4.5 | a = 0.03897 ± 0.0036, b = 2.086 ± 0.0039 | yes |
| exponential_area | 8.7 | a = 2.02 ± 0.004, b = 0.04796 ± 0.0045 | yes |
| constant | 120 | a = 2.054 ± 0.0025 | yes |

Verdict entry 208 `eea5eac71b31`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
