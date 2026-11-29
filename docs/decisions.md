# Decisions

The decisions that are the owner's, in order. Each is written when it comes up and is never
rewritten: what was chosen, and what came of it, is added underneath.

The form:

> **D<n>. Title** (date). What the last step left open, in a sentence or two.
> (a) the cheapest way on: what it costs, what it would settle;
> (b) the next; (c) leave it here.
> I recommend (a), because ...
>
> *Chosen:* (date) what the owner chose, in their words where they gave them.
> *What came of it:* the study, and whether the recommendation turned out right.

---

**D1. Which world, and the first steps** (2026-11-29). The owner wanted to use his research
loop on data from a simulated world that is small enough for his resources and holds a
problem that is open today, and asked for ideas. I put four:

(a) a best-path world (a grid of random numbers, a path that steps right or up, the best
total it can collect): open for every kind of number but two, about 40 ms of one core for a
2,000 by 2,000 grid, and with solved cases to check the loop on first;
(b) two random strings and the longest sequence common to both: open since 1975, the same
kind of code, a good second world;
(c) a sandpile grown from one cell: open and purely geometric, but its answer is an outline
and not a law of one variable;
(d) the smallest-total path free to go any way: the famous one, too heavy at the precision
needed.

I recommended (a), in three steps: the solved world as a registered check of the loop; then a
family of worlds that passes through the solved one; then the two-strings world.

*Chosen:* (2026-11-29) "Love, your suggestion, go with it, but let's log those other ideas as
separate potential projects to follow this. Commence the build as suggested".

*How I read it.* (a) is this project. (b), (c) and (d) are logged in
[next-projects.md](next-projects.md) as separate projects. That includes the two-strings
world, which was both my third step and one of "those other ideas": I have taken his sentence
to move it out of this project. In its place the plan proposes two further stages inside this
world (a law across kinds of number, and the shape across directions). Those two are my
proposal and he has not seen them.

*What came of it:* the simulator, its tests and a second implementation of the exponential
world were built the same day. Stage 0, the registered check, is `studies/instrument`.
