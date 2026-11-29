# How does limit of the reading depend on q?

**Verdict: found**: constant, `y = a`

constant passed its held-out test; logarithmic also passed and stays within 50% of it at every measured setting; power also passed and stays within 50% of it at every measured setting; linear also passed and stays within 50% of it at every measured setting; exponential also passed and stays within 50% of it at every measured setting; exponential_area also passed and stays within 50% of it at every measured setting.

- Fitted to the fit settings (what was pre-registered): a = 2.001 ± 0.0034.
- Refitted to every measured setting: a = 2.002 ± 0.0026.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.89.
- Robustness: 6 of 6 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-family`, ledger entry 173 `10b3df91b792` |
| Asked | 2026-11-29T17:26:57+00:00 |
| x, y | q; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-family.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-family-173.jsonl` |
| Questions in this ledger | 11 (this was number 11); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| q | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 1 | 1.99 | ± 0.00714 (given) | 0 |  |
| 0.2 | 1 | 2.01 | ± 0.00884 (given) | 0 |  |
| 0.4 | 1 | 2 | ± 0.00783 (given) | 0 |  |
| 0.5 | 1 | 2.01 | ± 0.00911 (given) | 0 |  |
| 0.6 | 1 | 2 | ± 0.00616 (given) | 0 |  |

## Round 1: found

### Fits to 5 settings (log space)

best fit by BIC: constant (r2=0.0000); no dependence on x earns its extra constants.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| constant | 0 | a = 2.001 ± 0.0034 | 0 | yes |
| logarithmic | 1.2 | a = 0.003277 ± 0.0048, b = 2.004 ± 0.0066 | 0.1297 | yes |
| power | 1.2 | a = 2.004 ± 0.0066, b = 0.001636 ± 0.0024 | 0.1295 | yes |
| linear | 1.5 | a = 0.005989 ± 0.017, b = 1.998 ± 0.0073 | 0.03445 | yes |
| exponential | 1.5 | a = 1.998 ± 0.0073, b = 0.002989 ± 0.0086 | 0.03439 | yes |
| exponential_area | 1.6 | a = 2 ± 0.0055, b = 0.000929 ± 0.012 | 0.001695 | yes |

Held-out settings chosen: q = 0.7, 0.8, 0.9, where constant, logarithmic, power, linear, exponential, exponential_area disagree most.

Can these settings decide between constant and logarithmic? Not in expectation: a BIC difference of -1.3 over all 8 settings, against a margin of 10; no number of repeats at these settings would. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 183) started

| Law | q | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| constant | 0.7 | 2 | 1.99 to 2.01 | 177 `333948868200` |
| constant | 0.8 | 2 | 1.99 to 2.01 | 177 `333948868200` |
| constant | 0.9 | 2 | 1.99 to 2.01 | 177 `333948868200` |
| logarithmic | 0.7 | 2 | 1.99 to 2.01 | 178 `0241476bff7e` |
| logarithmic | 0.8 | 2 | 1.99 to 2.01 | 178 `0241476bff7e` |
| logarithmic | 0.9 | 2 | 1.99 to 2.02 | 178 `0241476bff7e` |
| power | 0.7 | 2 | 1.99 to 2.01 | 179 `7240623fd793` |
| power | 0.8 | 2 | 1.99 to 2.01 | 179 `7240623fd793` |
| power | 0.9 | 2 | 1.99 to 2.02 | 179 `7240623fd793` |
| linear | 0.7 | 2 | 1.99 to 2.02 | 180 `03ed5219bf74` |
| linear | 0.8 | 2 | 1.99 to 2.02 | 180 `03ed5219bf74` |
| linear | 0.9 | 2 | 1.98 to 2.02 | 180 `03ed5219bf74` |
| exponential | 0.7 | 2 | 1.99 to 2.02 | 181 `58cffcef2e1e` |
| exponential | 0.8 | 2 | 1.99 to 2.02 | 181 `58cffcef2e1e` |
| exponential | 0.9 | 2 | 1.98 to 2.02 | 181 `58cffcef2e1e` |
| exponential_area | 0.7 | 2 | 1.99 to 2.02 | 182 `ca2ed915bb68` |
| exponential_area | 0.8 | 2 | 1.98 to 2.02 | 182 `ca2ed915bb68` |
| exponential_area | 0.9 | 2 | 1.97 to 2.03 | 182 `ca2ed915bb68` |

### Held-out measurements

| q | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.7 | 1 | 2.01 | ± 0.0083 (given) | 0 |  |
| 0.8 | 1 | 2 | ± 0.00635 (given) | 0 |  |
| 0.9 | 1 | 2 | ± 0.00754 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| constant | consistent | 0.89 | 3 of 3 |
| logarithmic | consistent | 0.93 | 3 of 3 |
| power | consistent | 0.93 | 3 of 3 |
| linear | consistent | 0.93 | 3 of 3 |
| exponential | consistent | 0.93 | 3 of 3 |
| exponential_area | consistent | 0.93 | 3 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| constant | 0 | a = 2.002 ± 0.0026 |
| logarithmic | 1.4 | a = 0.00299 ± 0.0037, b = 2.004 ± 0.0039 |
| power | 1.4 | a = 2.004 ± 0.0039, b = 0.001493 ± 0.0018 |
| linear | 1.8 | a = 0.005717 ± 0.01, b = 1.998 ± 0.0061 |
| exponential | 1.8 | a = 1.998 ± 0.0061, b = 0.002855 ± 0.005 |
| exponential_area | 1.9 | a = 2 ± 0.0045, b = 0.002152 ± 0.0049 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| constant | 0 | a = 2.002 ± 0.0026 | yes |
| logarithmic | 1.4 | a = 0.00299 ± 0.0037, b = 2.004 ± 0.0039 | yes |
| power | 1.4 | a = 2.004 ± 0.0039, b = 0.001493 ± 0.0018 | yes |
| linear | 1.8 | a = 0.005717 ± 0.01, b = 1.998 ± 0.0061 | yes |
| exponential | 1.8 | a = 1.998 ± 0.0061, b = 0.002855 ± 0.005 | yes |
| exponential_area | 1.9 | a = 2 ± 0.0045, b = 0.002152 ± 0.0049 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | constant | found | yes |
| without 0.1 | constant | found | yes |
| without 0.2 | constant | found | yes |
| without 0.4 | constant | found | yes |
| without 0.5 | constant | found | yes |
| without 0.6 | constant | found | yes |

Verdict entry 185 `bda527293e9d`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
