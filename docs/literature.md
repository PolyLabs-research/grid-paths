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

## Second search, 2026-11-30: the numbers on the best path, and the first-order argument

A second search by an agent, made after this project had measured which numbers the best
path collects in the exponential world and found a form for them
([stage-4.md](stage-4.md)). As before, this is its report condensed, and I have not read the
papers. "Read" means the agent read the passage; "its own working" marks what it derived.

**The form is a published theorem.** Martin, Sly and Zhang, "Convergence of the environment
seen from geodesics in exponential last-passage percolation" (arXiv:2106.05242; J. Eur. Math.
Soc. 2025). From their abstract (read): "for geodesics in the direction of the diagonal, the
limiting weight distribution has density (1/4 + x/2 + x^2/8)e^{-x}, and so is a mixture of
Gamma(1,1), Gamma(2,1) and Gamma(3,1) distributions with weights 1/4, 1/2, and 1/4
respectively." That is exactly the form this project's grids gave.

- They give it for every direction (their Proposition 1.5, read): in direction
  ((1 − ρ)², ρ²) the mixture weights are ((ρ⁴ + (1 − ρ)⁴)/(ρ² + (1 − ρ)²), 2ρ(1 − ρ),
  2ρ²(1 − ρ)²/(ρ² + (1 − ρ)²)). `gridpaths.firstorder.mixture` is this, with ρ written in
  terms of rows over columns.
- What converges (their Theorems 1.1 to 1.4, read): the empirical environment along the
  geodesic, tested against bounded continuous functions. Averages of unbounded functions,
  which a kind's quantile function is, are not stated.
- They say nothing about the time constant's dependence on the weights, a variance, or a
  comparison with size-biased numbers. They pose geometric weights as an open question.

**The first-order argument is published for the sister problem.** Bates, "Empirical
measures, geodesic lengths, and a variational formula in first-passage percolation"
(arXiv:2006.12580; Mem. Amer. Math. Soc. 2024). His Lemma 3.5 (read) is the argument used
here: the derivative of the time constant in the direction of a change to the weights is the
average of that change over the limiting path measures, where the derivative exists. Two
limits he states: differentiability is only guaranteed off a countable set, not at a chosen
distribution; and it is unclear whether every optimising measure is a limit of geodesics.
He remarks that the methods "could be adapted to last-passage percolation". Krishnan,
Rassoul-Agha and Seppäläinen (arXiv:2101.12324) write of such results that "no particular
nontrivial case can be identified where the limit holds".

**The two statements, checked a second time** (2026-11-30, while writing stage 4 up). Two
separate fetches of the papers' own text were asked for the statements word for word, and
agree with the above. For Martin, Sly and Zhang: the title, the density in the abstract, and
Proposition 1.5, which gives the chance that a number on the best path exceeds h in
direction ((1 − ρ)², ρ²) as (1 + ρ(1 − ρ)h / ((1 − ρ)² + ρ²)) × (1 + ρ(1 − ρ)h) × exp(−h).
Multiplied out, that is the mixture given above (my algebra, and what
`gridpaths.firstorder` is tested against). Their convergence is almost sure, for bounded
continuous functions. For Bates: Lemma 3.5 as described, with "differentiable off a
countable set", and his Remark 1.4 on last-passage percolation. What was read is the
introductions and the statements. The proofs were not read, by the fetches or by me.

**What was not found.**

- Any statement of the derivative of this model's limit at the exponential kind using Martin,
  Sly and Zhang's law; any expansion around the exponential or geometric kinds.
- Any comparison of the best path's numbers with size-biased numbers, or their variance.

**What that makes of this project's formula** (the agent's own reading, and mine):

- *A proved bound.* A world's best total is at least its total along the exponential world's
  best path. With Martin, Sly and Zhang's theorem that gives, for every kind, limit ≥ twice
  the average of its levelled quantile function over their mixture. This is `lower_bound`.
  It needs their convergence for the kind's quantile function, which is unbounded. For a
  kind bounded below that follows from the theorem as stated, since a bound from below needs
  the quantile function only approximated from below by bounded continuous functions; for a
  kind with no smallest number it needs a further step that has not been checked
  ([stage-4.md](stage-4.md), "A second derivation").
- *A supported conjecture.* That the bound is tight to first order, which is the formula
  itself, needs the derivative to exist at the exponential kind. That is not proved. The
  registered test of stage 4 is evidence for it.
- *An elementary consequence.* On the diagonal their mixture is one exponential number plus
  a number of further ones that is 0, 1 or 2 with chances a quarter, a half, a quarter. Its
  average excess over any level exceeds a size-biased number's by level² × exp(−level) / 8.
  That is why the formula's sign follows the way the quantile function curves.

Sources:

- Martin, Sly and Zhang 2021: https://arxiv.org/abs/2106.05242
- Bates 2024: https://arxiv.org/abs/2006.12580
- Krishnan, Rassoul-Agha and Seppäläinen 2023: https://arxiv.org/abs/2101.12324
- Gatea 2022 (the variational formula restated for this model): https://arxiv.org/abs/2209.14478
- van den Berg and Kesten 1993: https://projecteuclid.org/euclid.aoap/1177005507
