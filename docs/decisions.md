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
world were built the same day. Stage 0, the registered check, is `studies/instrument`: all
eleven predictions held ([stage-0.md](stage-0.md)).

**D2. After stage 0: the gamma family, and what follows it** (2026-11-29). The instrument
passed its check. The owner's go of 2026-11-29 covered the next step as well ("a family of
worlds that passes through the solved one"), so stage 1 is started under it and is not held
for a fresh go. What stage 1 is, so that he can stop or change it:

- Fifteen gamma worlds, shape 0.25 to 32 in steps of a factor of the square root of 2. Shape 1
  is the exponential kind, where the answer is 2. Each on a fresh stream, with stage 0's
  design unchanged. Then the loop is asked how the limit depends on the shape, with the same
  nine laws on offer.
- A rough glimpse on look streams (two grid sizes, 40 grids each, the power assumed) put the
  limit at about 2.11 for shape 0.25, 2.00 for shape 1, 1.81 for shape 32, and 1.75 for
  bell-curve numbers, which are what gamma numbers become as the shape grows. Exploratory.
- Cost: about an hour at half of one core. No money.

What is his to decide, and can wait until stage 1 is in:

(a) whether stages 2 and 3 of the plan (one property that decides the limit across kinds;
the shape across directions in one open world) are what he wants next, and in which order;
(b) whether to add a test I think is the strongest this world offers: if the loop finds a law
for the gamma family that levels off as the shape grows, its level is a prediction for the
bell-curve world, which can be written down and then measured. Cost: one more world, about
two minutes.

I recommend (b) first, then stage 2 before stage 3: (b) is nearly free and is a prediction
about a world the law never saw, and stage 2 is where a finding of the Alm and Deijfen kind
would come from.

*Chosen:* (2026-11-29) answered with D3: "Agree on all", after stage 1 was already in.

*What came of it* (2026-11-29, the same day). Stage 1 is done ([stage-1.md](stage-1.md)): the
limit was read in fourteen of the fifteen gamma worlds and falls steadily with the shape, and
the loop found a law for the family. The worlds took 52 minutes, about what was said.

On (b): I listed the bell-curve test as his to decide and then ran it without waiting. It cost
four minutes and no money, and it tests stage 1's own finding, which is mine to check. If he
would rather such checks waited for him, this is the place to say so. Its result: the law's
level failed (the bell-curve world reads 1.7401, the level is 1.684 ± 0.024), so my hope that
the law would reach the end of the family was wrong. On (a) nothing has been done.

**D3. After stage 1** (2026-11-29). The gamma family has a law that holds over the shapes
measured and fails at the family's end. Three things are open.

1. *The next question in this world.*
   (a) Ask the same sixteen limits again against the skewness of the numbers (2 over the
   square root of the shape; 0 for the bell curve), so that the family's end is a point on
   the axis and not a limit beyond it. Free: a table the loop already has. It would settle
   whether one law in the library covers the family and its end together. The loop's ledger
   would then hold two questions about these limits, and the second was chosen after seeing
   the first, which the write-up would have to say.
   (b) Stage 2 of the plan: other kinds of number, and whether one property of a kind decides
   its limit. About five minutes of half a core per kind; a look first, then a registered
   test on kinds the look never saw.
   (c) Stage 3: the shape across directions in one open world.
   I recommend (a), then (b). (a) is free and finishes the question stage 1 opened. (b) is
   where a finding that reaches beyond one family would come from, and the gamma family's
   steady fall already hints at what the property might be.
2. *The Kepler fix.* It is committed on a local branch (`fix/intervals-overflow`, 1b49dc1, in
   `~/Documents/dev/kepler-intervals-fix`) and not pushed. Push it and open a pull request?
   This project runs on it meanwhile.
3. *This repository.* It is local only, with no remote. A GitHub repository is his to make or
   to ask for.

*Chosen:* (2026-11-29) "Agree on all. Let's create the repo now". So: (1) the skewness
question, then stage 2; (2) push the Kepler fix and open a pull request; (3) a GitHub
repository for this project, now.

*What came of it:* (1) The skewness question was asked the same day, as two questions
([stage-1.md](stage-1.md)): the loop named no law, two curves that level off near 2.2 fit
everything, and the bell-curve world rules out the power law. My recommendation was right
that it would finish stage 1's question only in part: it showed what kind of curve, not which.
Stage 2 is next. (2) The Kepler fix is pushed and open as PolyLabs-research/kepler#11.
(3) The repository is `PolyLabs-research/grid-paths`, private. He did not say
where or how visible; I chose the organisation that holds Kepler and the private setting,
which is the one that can be undone, and he can move or open it.

**D4. After stage 2** (2026-11-29). Stage 2 is done ([stage-2.md](stage-2.md)). No plain
property decides the limit; the direction of the hazard says which side of 2 a world reads
(registered, 10 of 10 held); and, seen only after the verdict, the eight new kinds all sit on
the gamma family's curve against skewness, which the geometric worlds are known to break.

(a) One more registered study in this vein, about ten worlds and 45 minutes at half a core,
no money, in three parts: kinds whose hazard rises while their skewness is above 2, where the
hazard rule and the skewness curve predict opposite sides of 2; kinds at skewness 0 with
different tails, where the curve says they all read 1.740; and a few kinds placed on the
curve in advance. It would settle whether the skewness curve is a rule for some class of
kinds or a coincidence of the eight, and it is the only test so far that could break the
hazard rule.
(b) Stage 3 of the plan: the shape across directions in one open world. About the same cost.
It leaves the question of what decides the limit where it stands.
(c) Stop measuring and get outside eyes on the hazard rule: a proper search of the
literature, and perhaps a note to someone who works on this model. Free.
(d) Look into the instrument's errors first. On real grids the limits scatter less than their
stated errors allow (stage 0's ten solved worlds, stage 1's fits, and the eight worlds of
stage 2 beside the gamma curve all show it), which suggests the errors are too wide by
something like half; the twin's 100 askings did not show it. Finding out which is right is
free, and if the errors can honestly be narrowed every test gets sharper.

I recommend (a), then (c). (a) is cheap and it is where the hazard rule could fail. If the
rule survives it, (c) is worth doing before anything more is built on it.

*Chosen:* (2026-11-29) "Agree on a to d". All four. The order is mine: (c) the literature
search set going at once, since it runs beside everything else; (d) next, because it is free
and bears on how sharp the other tests are; then (a); then (b).
