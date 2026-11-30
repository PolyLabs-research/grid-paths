# A note that could be sent: not sent

Drafted 2026-11-30 for D4 (c). **It has not been sent to anyone, and sending it is the
owner's decision**: to whom, under whose name, and whether at all. The literature search
suggests Timo Seppäläinen, Firas Rassoul-Agha or James Martin for the percolation side and
Ward Whitt for the queueing side ([literature.md](literature.md)).

It is written for a specialist, so it uses the field's words and not this project's.

---

Subject: A hazard-rate regularity in the last-passage time constant: is it known?

Dear Professor ...,

I have been simulating last-passage percolation on Z^2 with i.i.d. site weights and up-right
paths, for weight distributions outside the solvable class, and have run into a regularity I
cannot find in the literature. I would be grateful to know whether it is known, obviously
true, or obviously false.

Write g(1,1) for the time constant on the diagonal, mu and sigma for the mean and standard
deviation of the weights, and r = (g(1,1) - 2 mu) / sigma. For exponential and geometric
weights r = 2. In every other case I have simulated:

- if the weight distribution has an increasing hazard rate, r < 2;
- if it has a decreasing hazard rate, r > 2.

Equivalently, g(1,1) lies below the "solvable" value 2 mu + 2 sigma for IFR weights and above
it for DFR weights. This holds in 36 distributions from fifteen families (29 IFR, 7 DFR),
with r determined to about 0.002 in each. A few values:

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
g(1,1) <= 4 mu for IFR weights, which is weaker if I have it right, and as far as I can see cannot give the
statement above, since it compares distributions at equal mean and variance.

Method, briefly: G(N,N) for N from 100 to 4,800, 100 independent grids at each N; the limit
is the intercept of a weighted least-squares fit of the mean of G(N,N)/N against N^(-2/3)
and N^(-1). On the exponential model (sampled exactly as the largest eigenvalue of a
Laguerre ensemble) this recovers 4 with an honest standard error, and in every non-solvable
case the standard deviation of G(N,N) scales as N^(1/3) to within error, as it should if
the model is in the KPZ class. Code and data are available.

Two further observations, in case they are of interest. For continuous right-skewed
distributions, r is very nearly a function of the skewness alone: nine such distributions lie
within 0.005 of the curve traced by the gamma family. Lattice distributions fall below that
curve, and at zero skewness r increases with the weight of the tails (uniform 1.7254, normal
1.7404, Laplace 1.7561).

With thanks for any pointer,

...
