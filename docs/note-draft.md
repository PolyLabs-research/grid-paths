# A note that could be sent: not sent

**It has not been sent to anyone.** Sending it is the owner's decision: to whom, under whose
name, and whether at all. He put it on hold on 2026-11-30 (D5): "hold off on the note for
now, I suspect we may pick up further questions on this and may want to expand the note".
This is the draft, kept up to date so that it is ready when he wants it.

- First drafted 2026-11-30 for D4 (c): the hazard-rate regularity alone.
- Expanded 2026-11-30 after stages 3b and 4: the first-order expansion at the exponential
  distribution, the lower bound, and the thin-rectangle observation. The count of
  distributions is brought up to date.
- Expanded 2026-11-30 after stage 4b: the derivative along the gamma family from the
  geodesic's own environment.
- Expanded 2026-11-30 after stage 5: integer weights, the identity, and the derivative
  through the union of geodesics.
- Expanded 2026-12-01 after stages 5b and 6 (D8): the geometric geodesic's near-form, and
  what rounding does; the repository's address, now that it is public.
- Expanded 2026-12-01 after stages 5c and 8: a form for the union of geodesics, and the
  tails' small effect at the thin end.
- Expanded 2026-12-02 after stages 5d and 9: where the union form breaks, and thin
  rectangles for skewed weights.
- Expanded 2026-12-03 after stage 10: the thin-rectangle constant as a function of skewness.
- Expanded 2026-12-04 after stage 11: one formula in the skewness for every direction, with
  its curvature read from normal weights.
- Expanded 2026-12-04 after stages 12 to 14: integer weights through W + U, the tails at
  s = 0, and a cubic term above s = 2 (with its failure at p = 1).
- Corrected and expanded 2026-12-05 after an independent review and stage 15: the formula's
  scope near s = 0, and one far-tail measure tried.
- Expanded 2026-12-05 after stage 16: at s = 0 it is the lower tail.

The literature search suggests Timo Seppäläinen, Firas Rassoul-Agha or James Martin for the
percolation side and Ward Whitt for the queueing side ([literature.md](literature.md)).
James Martin is an author of the theorem that sections 2 and 3 below rest on.

It is written for a specialist, so it uses the field's words and not this project's. Every
number in it is on this repository's record; where a statement is a reading and not a
registered result, the note says "observed" or "suggests".

---

Subject: Last-passage time constants away from the solvable weights: a hazard-rate
regularity and a first-order expansion. Are they known?

Dear Professor ...,

I have been simulating last-passage percolation on Z^2 with i.i.d. site weights and up-right
paths, for weight distributions outside the solvable class. Three things have come out of it
that I cannot find in the literature. I would be grateful to know whether they are known,
obviously true, or obviously false.

Notation. g(x, y) is the time constant in direction (x, y), mu and sigma the mean and
standard deviation of the weights, and

    r(p) = (g(1, p) - mu (1 + p)) / (sigma sqrt(p)),    r = r(1).

For exponential and geometric weights r(p) = 2 for every p, and Martin (2004) gives
r(p) -> 2 as p -> 0 for every weight distribution with enough moments.

**1. A hazard-rate regularity.** In every case I have simulated:

- if the weight distribution has an increasing hazard rate, r < 2;
- if it has a decreasing hazard rate, r > 2.

This holds in 53 distributions from sixteen families (40 IFR, 13 DFR), with r determined to
about 0.002 in each, and in every direction I have measured for three of them (p from 1 to
1/181). A few values on the diagonal:

    DFR   gamma(0.5) 2.058    Weibull(0.8) 2.061    Lomax(8) 2.077
          hyperexponential 2.056    negative binomial(r = 0.5) 2.048
    IFR   gamma(2) 1.944    Weibull(1.5) 1.905    normal 1.7404    uniform 1.7254
          Poisson(2) 1.846    negative binomial(r = 3) 1.920
          Bernoulli(0.1) 1.934    Bernoulli(0.03) 1.979    Bernoulli(0.5) 1.6394

The sparse Bernoulli and Poisson cases were chosen because their skewness is above that of
the exponential while their hazard rate increases, and because the elementary bounds I know
do not decide the sign of r - 2 there. As checks, Bernoulli(1/2) agrees with the simulations
of Greenberg, Schlunk and Whitt (1993), and Bernoulli(0.8) gives r = 1.0000, the flat-edge
value.

The comparison in convex order (Greenberg, Schlunk and Whitt; Martin 2004) gives
g(1,1) <= 4 mu for IFR weights, which is weaker if I have it right, and as far as I can see
cannot give the statement above, since it compares distributions at equal mean and variance.

**2. A first-order expansion at the exponential distribution.** Write a weight as w = Q(E)
with E a standard exponential variable and Q nondecreasing (Q is the quantile function
composed with 1 - e^{-E}, so E is the cumulative hazard of w), and X = (Q(E) - mu) / sigma.
The exponential model is Q(E) = E.

Couple the two environments through E. The geodesic of the exponential environment is an
admissible path in the other, so the passage time is at least the sum of Q(E) along it. By
Martin, Sly and Zhang (arXiv:2106.05242) the empirical distribution of the weights along the
exponential geodesic in the diagonal direction converges to

    nu(dx) = (1/4 + x/2 + x^2/8) e^{-x} dx,

the mixture of Gamma(1), Gamma(2), Gamma(3) with weights 1/4, 1/2, 1/4. That gives a lower
bound for every weight distribution,

    r >= 2 E_nu[X],                                                          (B)

For weights bounded below this follows from their Theorem 1.1 as stated: Q is nondecreasing
and left-continuous, so it is an increasing limit of bounded continuous functions, and a
lower bound needs no more. For weights unbounded below (normal, say) the small values of E
on the geodesic need a further argument, which I have only sketched (the on-path weights
dominate i.i.d. exponentials by Harris-FKG). (B) never exceeds sqrt(17)/2 = 2.0616, and it
is below 2 for every IFR distribution, so it can only speak for the DFR side. Linearising
(B) at
Q = id, and supposing, by the usual envelope argument, that the first-order term of the
bound is the first-order term of r itself, gives

    r = 2 + s(Q) + higher order,
    s(Q) = E[E^2 X] / 4 - E[E X] = (1/2) E[X''(G)],   G ~ Gamma(3).           (F)

Bates (arXiv:2006.12580) proves the corresponding statement for first-passage percolation,
with differentiability outside a countable set. I have not found (F), or any derivative or
expansion of the last-passage time constant at the exponential distribution, stated
anywhere. Three consequences:

- s(Q) >= 0 for convex Q and <= 0 for concave Q. A decreasing hazard rate is a convex Q. So
  near the exponential distribution the regularity of section 1 is the sign of the
  first-order term.
- With their Proposition 1.5 for a general direction, the same argument gives
  r(p) = 2 + v(p) s(Q) + higher order, with v(p) = 4 sqrt(p) / (1 + sqrt(p))^2.
- The bound (B) is itself above 2 for gamma weights with shape in (0.146, 1), Weibull
  weights with shape in (0.485, 1) and Lomax weights with alpha > 3.33, among them all seven
  continuous DFR distributions I have simulated (2.026 to 2.051). If I have this right,
  r > 2 is then a theorem for those, given yours.
- For a perturbation of the exponential density, s(Q) = (skewness - 2) / 12 to first order.
  So r = 2 + (skewness - 2)/12 near the exponential, whatever the family, which is what the
  "further observations" at the end of this note see from far away. The slope of r against
  skewness measured across the gamma family at shape 1 is 0.083 +- 0.005.

I tested (F) on eight distributions close to the exponential, none simulated before, with
the predictions fixed in advance. Diagonal direction; standard errors 0.0011 to 0.0013:

    weights                         2 + s(Q)     measured r
    gamma(0.85)                     2.0141       2.0132
    gamma(1.2)                      1.9855       1.9847
    Weibull(0.9)                    2.0277       2.0260
    Weibull(1.12)                   1.9733       1.9709
    E + 0.4 exp(-E)                 2.0277       2.0269
    E - 0.4 exp(-E)                 1.9773       1.9780
    E + 0.25 sin E                  1.9689       1.9648
    E - 0.25 sin E                  2.0311       2.0259

The last two have a hazard rate that is not monotone, so section 1 says nothing about them;
(F) gives the sign and the size. In two other directions:

    Weibull(0.9)       p = 1/4:  2.0246 predicted, 2.0214 measured;  p = 1/16:  2.0177, 2.0182
    E - 0.4 exp(-E)    p = 1/4:  1.9798 predicted, 1.9804 measured;  p = 1/16:  1.9855, 1.9861

Measured values tend to lie slightly below 2 + s(Q) (by up to four standard errors for the
two sinusoidal cases, which have the largest |s|), as a second-order term would give. Far
from the exponential the first-order term has the right sign and the wrong size (normal:
s = -0.154, r - 2 = -0.260), and for lattice distributions it fails, as it should. None of
my 50 earlier diagonal values is below the bound (B) by more than a third of a standard
error.

As a check of the simulation against the theorem: on exponential grids up to 4000 by 4000,
the weights along the middle half of the geodesic, extrapolated in N, have mean
2.0002 +- 0.0010 and variance 2.489 +- 0.010 (nu has mean 2 and variance 5/2), and their
mean excess over eleven levels matches nu within 2.3 standard errors.

Away from the exponential distribution the same argument, with the geodesic's own
environment in place of nu, appears to give the derivative too. Along the gamma family,
writing X_k(E) for the standardised Gamma(k) weight with cumulative hazard E,

    d r / d log k  =  2k E_{pi_k}[ dX_k(E)/dk ],

where pi_k is the empirical law of E along the Gamma(k) geodesic, measured by simulation
(grids up to 4000 by 4000). With predictions fixed in advance, at shapes 0.6, 3.4 and 19 this
gave -0.0801, -0.0677 and -0.0359, against -0.0827 +- 0.0027, -0.0686 +- 0.0020 and
-0.0408 +- 0.0017 measured from the time constants at k / sqrt(2) and k sqrt(2). With nu in
place of pi_k it gives -0.0528, -0.0901 and -0.0514. So pi_k depends on k (the geodesic
uses the upper tail less as k grows), and it is pi_k, not nu, that carries the derivative.

**Integer weights.** For lattice weights the geodesic is not unique, and the argument above
fails with any single geodesic: with the leftmost one, the one-sided rates are off by an
order of magnitude. What works is the set of all geodesics. Move the law so that the
distribution function at j falls by c_j per unit of a parameter, with the uniform variables
fixed. Raising a vertex by one gains one if and only if it lies on some geodesic; lowering
one loses one if and only if it lies on every geodesic. The two rates agree because of an
identity I could not find stated: raising a vertex of weight j on some geodesic by one makes
it lie on every geodesic, and conversely. Hence, on average, at any size and for any i.i.d.
integer law,

    #{vertices of weight j + 1 on every geodesic}  =  P(j + 1) / P(j)  ×
    #{vertices of weight j on some geodesic}.

So, if the rare raised vertices act independently (which I have not proved),

    d g / d t  =  2 Σ_j  u_j c_j / P(j),

with u_j the expected number of weight-j vertices on some geodesic per anti-diagonal. For
Poisson weights moved along the mean, c_j = P(j), so dg/dλ = 2 u, the number of vertices
per anti-diagonal on some geodesic. With predictions fixed in advance this gave, for
dr/dλ, -0.0428 at λ = 1 and -0.0080 at λ = 4, against -0.0503 +- 0.0031 and
-0.0085 +- 0.0004 measured from coupled samples; for geometric weights with q = 0.7
moved toward the negative binomial, -0.0790 against -0.0810 +- 0.0014.

**The geometric geodesic.** You ask what the geodesic collects for geometric weights. With
theta = -ln q, the empirical law of the weights along the leftmost geodesic is, to about 1%
in each class for q from 0.3 to 0.8,

    P(j) (a + b j + (theta j)^2 / 8),     P(j) = (1 - q) q^j,

with a and b fixed by total mass 1 and mean (q + sqrt q)/(1 - q): nothing fitted. The
x^2/8 of your density survives, at x = theta j. With predictions fixed in advance it fitted
at q = 0.3, 0.58 and 0.72 and not at q = 0.42, and the misses lean one way (slightly more
zeros and fewer ones than it says at eight of nine values of q), so it is close and not
exact. Your law simply rounded down, floor(E / theta) with E ~ nu, does not fit at q <= 0.42.
For the union of geodesics there is a form that held at every fresh q tried (0.27, 0.45,
0.62, 0.86; predictions fixed in advance): the expected number of weight-j vertices per
anti-diagonal on some geodesic is P(j)(A + B j + C j^2) with B = theta/2 + theta^2/4 and
C = theta^2/8, the j and j^2 terms of your 1/4 + x/2 + x^2/8 at x = theta (j + 1), and A
fixed by the identity sum_j (j + 1) u_j = (1 + sqrt q)^2 / (2 sqrt q (1 - q)), which the
derivative formula requires along the geometric family, where r is constant. By the identity above, the
vertices on every geodesic then follow your density read at x = theta j. It holds down to
q = 0.18 and fails by q = 0.12, where the union takes fewer zeros than it says. Its constant
is your density's at the class top less theta^2/48 + O(theta^4).

**3. Thin rectangles.** For normal and uniform weights r(p) rises steadily toward 2 as p
falls: 1.740 and 1.725 at p = 1; 1.943 and 1.938 at p = 1/181. From p = 1/16 down the two
agree within their errors, and Laplace weights agree with them at p = 1/16 and 1/32, though
the three differ by 0.03 at p = 1. Bernoulli(1/2) does not join them (0.03 lower at
p = 1/32). Observed, not predicted: (2 - r(p)) / v(p), with the v(p) of section 2, falls
from 0.26 and 0.27 at p = 1 to about 0.22 for both distributions at p <= 1/45. That would
make the next term in Martin's expansion linear in p,

    g(1, p) = mu + 2 sigma sqrt(p) + (mu - c sigma) p + ...,    c close to 0.9

for these two distributions (c = 0 for the solvable ones). Is the order of that term, or
its dependence on the distribution, known? (For Laplace and Student t(5) weights the constant
c above comes out about 7% larger than for normal, uniform, logistic and triangular ones, in
tests fixed in advance; the order of the correction does not change.) For skewed weights the same
holds by skewness: gamma, Weibull and lognormal weights of skewness 0.5 give one constant on
thin rectangles (0.164, against 0.222 at skewness 0 and 0 at skewness 2), and Poisson weights
of that skewness join them. Across skewness s from 0 to 3 the constant is described by
(2 - s)/12 + 0.0144 (2 - s)^2, the slope at s = 2 being the first-order one; fitted on gamma
weights, it predicted Weibull weights at four skewnesses in a test fixed in advance.

The same form seems to hold in every direction, with a curvature that depends on p alone.
For continuous weights of skewness s in [0, 2] whose tails resemble the gamma family's,

    r(p)  =  2 - v(p) [ (2 - s)/12 + b(p) (2 - s)^2 ],

where b(p) = ((2 - r_N(p)) / v(p) - 1/6) / 4 is read from normal weights' r_N(p) at the same
p. It is 0.0233 at p = 1, 0.0173 at p = 1/16, and about 1/72 for thin rectangles, where the
form becomes (2 - s)(8 - s)/72. Nothing is fitted to the distribution. In a test fixed in
advance it predicted six new cases within 0.004:

- lognormal and beta(3, 4.91) weights at p = 1;
- Weibull at p = 1/8;
- lognormal at p = 1/5.66;
- gamma at p = 1/16;
- half-normal at p = 1/22.6.

The first-order line alone, and the p = 1 curvature used at p = 1/16, both failed there. The
scatter is somewhat above the errors, so I would call it close, not exact. It does not hold
at or near s = 0 for p = 1, where the tails matter (above, and below). Above s = 2.5 it
underestimates r, by up to 0.014 at p = 1 and less for thin rectangles; between 2 and 2.4 it
is about right (observed).

Three further tests, each fixed in advance, refine this:

- **Integer weights.** An integer-valued W is the floor of W + U, with U uniform on (0, 1) and
  independent. Rounding barely moves r (above), so W should read as W + U, whose skewness
  is k3 / (Var W + 1/12)^(3/2). With that skewness in the formula, six new Poisson and
  negative binomial cases (sd at least 0.71, p from 1 to 1/16) came within 0.0034. Their own
  skewness misses by up to 0.028. It fails for coarse laws (sd 0.56 or less), which read
  above it.
- **Tails at s = 0, p = 1.** Symmetric laws read r_N + 0.235 (F1 − F1_N), with F1 the
  first-order score of section 2. This held for beta(2, 2) and exp(−|w|^4) weights to 0.001.
  It failed for Student t(6), which reads 0.006 higher: power tails are undercounted. The term
  does not vanish quickly for skewed laws (it is still 0.5 to 0.9 of itself at s = 0.22).
- **Above s = 2.** One more term, e (2 − s)^3 v(p) with e = 0.0019 fitted once, carried four
  new cases at p = 1/2 to 1/16. It failed at p = 1 for Weibull(0.75) and a hyperexponential,
  which read 0.007 and 0.011 above it.

What remains at p = 1 is a tail effect: at fixed skewness, heavier far tails give a larger r,
at s = 0 and above s = 2 alike. One measure, the excess of E[max of 1,024 standardised
weights] over the gamma law's, scaled by (s − 1.33)^2, got the direction right on six new laws
in a test fixed in advance. It did not get the sizes. It undercounted t(5) by 0.008 and
overcounted a lognormal, and an asymmetric Laplace law at s = 1.28 read 0.0045 low where it
predicted nothing. With two-piece laws built as mirror images of each other (same variance,
skewness and kurtosis, tails swapped), it turns out that at s = 0 the effect sits mostly in
the lower tail. r = r_N + 0.0010 U + 0.0064 L, with U and L how much further the largest and
smallest of 4,096 standardised weights reach than the normal's, predicted six new laws within
0.0056 in a test fixed in advance. So a longer lower tail gives a larger r. Away from s = 0 I
cannot yet say which tail acts. With one upper half fixed and the lower half lengthened, the
effect changes sign near s = 0.6 and lowers r from s = 1 on (observed).

**Method, briefly.** G(N, N) for N from 100 to 4,800, at least 100 independent grids at
each N; the limit is the intercept of a weighted least-squares fit of the mean of G(N, N)/N
against N^(-2/3) and N^(-1). On the exponential model (sampled exactly as the largest
eigenvalue of a Laguerre ensemble) this recovers 4 with an honest standard error, and in
every non-solvable case the standard deviation of G(N, N) scales as N^(1/3) to within error,
as it should if the model is in the KPZ class. Rectangles are handled the same way at fixed
aspect ratio. Every test above was written down, with its pass mark, before the grids that
test it were generated. Code, data and the full record are public:
https://github.com/PolyLabs-research/grid-paths.

Two further observations, in case they are of interest. For continuous right-skewed
distributions, r is very nearly a function of the skewness alone: nine such distributions lie
within 0.005 of the curve traced by the gamma family. Lattice distributions fall below that
curve, and at zero skewness r increases with the weight of the tails (uniform 1.7254, normal
1.7404, Laplace 1.7561). Rounding suggests why lattice laws fall below it: W = floor(X / s)
has nearly the time constant of X (r within 0.04 for s up to 1.5 sd(X); exactly, for X
exponential), while rounding moves the skewness, so every rounded law I tried lands below
the curve, by about 0.02 (s / sd(X))^2. What little r does move goes down for X with an
increasing hazard rate; for the two decreasing ones I tested it did not measurably move.

With thanks for any pointer,

...
