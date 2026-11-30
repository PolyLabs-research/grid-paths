# What the literature says

Written 2026-11-30. This is D4 (c). A search of the literature was made on 2026-11-29 by a
separate agent given the mathematical question and none of this project's results beyond two
numbers to compare. What follows is its report, condensed. I have not read the papers myself.
Where it says "read", the agent read the passage in the paper; "its own working" marks things
it derived and nobody has checked.

In the literature this world is last-passage percolation, or the corner growth model. With g
the limit of the best total over the side of a square grid, m the average of the numbers and
s their spread, this project's limit of the reading is r = (g - 2m)/s.

## The hazard rule

**Nothing found states it, conjectures it, proves it or refutes it**, in terms of hazard
rates or of any other class of distributions, for this model, for queues in series, or for
directed polymers.

The nearest things:

- **That the limit depends on more than the average and the spread was conjectured in 1991**
  and has been open since. Glynn and Whitt, "Departures from many queues in series" (1991,
  read): "We conjecture that the limit depends on the service-time distribution beyond its
  first two moments. (This is confirmed by simulation.)" This project's stage 1 is a
  measurement of that dependence across a family.
- **One ordering is known to carry over.** If one kind of number is more variable than
  another in a precise sense (convex order), its limit g is at least as large (Greenberg,
  Schlunk and Whitt 1993, read in preprint; the step they left open was closed by Martin
  2004). The agent's own working from this: for a rising hazard, r is at most 2m/s, and for
  a falling hazard at least 2m/s. Both point the same way as the hazard rule and both are
  weaker, since m/s is at least 1 for a rising hazard and at most 1 for a falling one. Its
  own working again: this route cannot prove the rule, because two kinds with the same
  average and spread are never ordered this way unless they are the same.
- **The solved formula is known to fail in general**, and to hold at the thin-strip edge for
  every kind (Martin 2004, read; Georgiou, Rassoul-Agha and Seppäläinen 2017, read: "Very
  little is known in general").
- **A 2026 paper bounds g up to constants** for any kind of non-negative number (Baslingker,
  Spivak and Virág, November 2026, read). It does not give the constant.

## Numbers to compare with

| Kind | Published | In this project's terms | This project |
| --- | --- | --- | --- |
| a fair coin with faces 0 and 2 | best total over the side between 3.604 and 3.630 at side 1,000 (ten runs); limit put between 3.60 and 3.70 (Greenberg, Schlunk and Whitt 1993) | limit of the reading between 1.60 and 1.70 | tested in `studies/rivals` |
| a coin with p = 0.8 | the best path collects a 1 at almost every step, so g = 2 (the "flat edge"; Rassoul-Agha 2018, read) | exactly 1 | tested in `studies/rivals` |
| exponential, at side 1,000 | 3.951 (same 1993 runs, ten grids) | reading 1.952 | the known formula gives 1.956 at that side |
| bell-curve numbers | no value in this model's form. A proved ceiling of 1.1364 per step (Hu and Shao 2009; the agent's own evaluation) | r at most 2.273 | 1.7404 ± 0.0011 |
| uniform numbers | none found | | tested in `studies/rivals` |

Two published values for bell-curve numbers use other rules for the path and cannot be
converted.

## Sweeps across kinds

**None found for this world.** The only comparison of kinds by simulation is the 1993 paper,
with two kinds. No formula in skewness, kurtosis or hazard was found. The study that found
such a regularity in the sister problem (Alm and Deijfen 2015) has no counterpart here.

## Things the search turned up that bear on the next steps

- **Sparse coins are the hardest case for the hazard rule.** The agent's own working, not
  checked: for a coin that rarely comes up, the distance of r from 2 is of the order of p,
  and what is proved does not settle its sign. It suggested p between 0.02 and 0.1.
  `studies/rivals` has two such coins.
- **A reading in terms of queues.** Its own working, from a formula in Georgiou,
  Rassoul-Agha and Seppäläinen 2017: r is twice the mean wait, over the spread of the
  service times, at the arrival rate where the mean time in the queue equals the mean time
  between arrivals. The hazard rule then says that wait is less than one spread for a rising
  hazard and more for a falling one. People who work on queues may know that form.
- **Any kind whose largest value is within one spread of its average reads at most 2.** A
  short proved case of the rule's rising side (its own working; it covers coins with p of a
  half or more).
- **Nothing is known about the next term at the thin-strip edge**, which is what stage 3
  measures.

## Who works on this

From recent papers: Timo Seppäläinen (Wisconsin), Firas Rassoul-Agha (Utah), Christopher
Janjigian (Purdue), on the shape for general kinds; James Martin (Oxford), who proved the
thin-strip result; Bálint Virág and co-authors (Toronto), the 2026 bounds; Ward Whitt
(Columbia) and Peter Glynn (Stanford), who posed the question in 1991. Some affiliations are
from the agent's memory and not checked.

A short note asking whether the hazard rule is known is drafted in
[note-draft.md](note-draft.md). It has not been sent, and sending it is the owner's decision.

## What was searched and not found

Hazard rate, failure rate and the usual reliability classes, each with last-passage
percolation, corner growth, directed polymers, queues in series and flow-shop scheduling;
ground-state energies for bell-curve or uniform numbers on right-and-up paths; simulations
of the limit for gamma, weibull, uniform or lognormal numbers; a second term at the
thin-strip edge; an expansion for sparse coins. Not read in full: Martin's 2006 survey;
Baccelli, Borovkov and Mairesse 2000; Krug, Meakin and Halpin-Healy 1992; Stoyan 1983.

## Sources

- Glynn and Whitt 1991: https://projecteuclid.org/euclid.aoap/1177005838
- Greenberg, Schlunk and Whitt 1993: https://doi.org/10.1017/S0269964800002850
- Martin 2004: https://arxiv.org/abs/math/0301055
- Georgiou, Rassoul-Agha and Seppäläinen 2017: https://arxiv.org/abs/1510.00859
- Rassoul-Agha 2018: https://arxiv.org/abs/1804.05715
- Baslingker, Spivak and Virág 2026: https://arxiv.org/abs/2611.24319
- Hu and Shao 2009: https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/1509/1864.pdf
- Lin and Seppäläinen 2010: https://arxiv.org/abs/1009.4967
- Alm and Deijfen 2015: https://arxiv.org/abs/1412.5924
