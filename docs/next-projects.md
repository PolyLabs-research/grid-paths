# Projects that could follow this one

Logged 2026-11-29 at the owner's request ("let's log those other ideas as separate potential
projects to follow this"). Each is a world that can be simulated on small resources and holds a
problem that is open today. None has been started. They are listed in the order I would take
them, with what was checked on the web that day and what is from memory.

## 1. Two random strings: the longest sequence common to both

**The world.** Two strings of random letters, each n letters long, from an alphabet of k
letters. The quantity is the length of the longest sequence of letters that appears, in order
but not necessarily side by side, in both strings. Divided by n it settles to a number that
depends on k (the Chvátal–Sankoff constants).

**What is open.** The value of that number for any k. For two letters it is about 0.8122; the
proven bounds are 0.788071 to 0.82628 (Lueker 2009), with the lower bound since raised to
0.792665 (Heineman and others 2024). It has been open since Chvátal and Sankoff posed it in
1975. A neat guess, 2/(1 + sqrt 2), was shown to be wrong.

**Why it fits.** It is this project's world with one change: the best path crosses a grid
whose cell (i, j) is a match when letter i of one string equals letter j of the other, so the
cells are no longer independent. The same kind of code serves. From memory, not checked on
2026-11-29: a simplified version with independent cells is solved exactly, with limit
2/(1 + sqrt k), which would be the known answer to check the instrument on. The knob is k.

**First step.** A simulator checked against the solved simplified version, then the limit
for k = 2 to 16 by this project's method, and the question: how does the gap between the
real world and the simplified one depend on k?

**Cost.** Plain code is n squared per pair of strings, as here. A bit-parallel method cuts
that about sixty-fold.

Sources: [Chvátal–Sankoff constants](https://en.wikipedia.org/wiki/Chv%C3%A1tal%E2%80%93Sankoff_constants),
[Heineman and others 2024](https://arxiv.org/pdf/2407.10925),
[Tiskin 2022](https://arxiv.org/abs/2212.01582).

## 2. A sandpile grown from one cell

**The world.** A grid. Grains are dropped on one cell; any cell holding four or more grains
gives one to each neighbour, until nothing can move. There is no randomness. The quantity is
the outline of the pile.

**What is open.** The outline. It is proved that the pile, shrunk to a fixed size, settles to
a limit shape (Pegden and Smart 2013), but the shape has no known description. Simulations
suggest it is convex with flat stretches; neither is proved, and it has not even been shown
that the outline is not a circle. Close relatives are solved (a "leaky" sandpile, some other
lattices).

**Why it fits less well.** It is purely geometric and exactly repeatable, which suits a
simulator. But the answer is an outline, not a law of one variable, and the loop fits one x
against one y from a fixed library of laws. Big piles also cost more than big grids here.

**First step.** Measure the pile's radius along the axis and along the diagonal as grains are
added, and ask the loop whether their ratio settles to a number other than 1. That one
question is the right shape for the loop, and it bears on "not a circle".

Sources: [Levine, slides](https://pi.math.cornell.edu/~levine/apollonian-slides.pdf),
[the leaky sandpile on isoradial graphs](https://arxiv.org/html/2509.06648v1).

## 3. The smallest-total path, free to go any way

**The world.** A grid whose edges hold random numbers (times). The quantity is the smallest
total along any path between two points, whichever way it wanders. This is first-passage
percolation, the older and more famous sister of this project's world.

**What is open.** The shape of the region reached in a given time, for every kind of number.
Not one case is solved.

**What is known from simulation.** Alm and Deijfen (2015) found that the speed is almost
exactly a straight line in one statistic of the numbers, the expected smallest of four draws:
1.5 times it along the axis and 1.56 times it along the diagonal, for many kinds of number,
with one uniform kind slightly off. They asked whether, for kinds with the same average, the
time constant always falls as the spread grows, whether some other property than the average
decides it, and how far the shape is from a circle. Ahlberg (2020) proved that a bound
suggested by those simulations fails for some kinds. Their study took more than 19 years of
processor time on 28 machines.

**Why it is last.** Finding the smallest total needs a shortest-path search, which is far
slower than this project's row-by-row sweep, and the precision that makes a law visible is
what cost them 19 years. It would want rented machines, and the method worked out here.

**First step.** Reproduce one of their numbers at lower precision; then carry over whatever
this project finds decides a world's reading, and ask whether it holds there too.

Sources: [Alm and Deijfen 2015](https://arxiv.org/abs/1412.5924),
[Ahlberg 2020](https://arxiv.org/abs/1911.09949).

## Parked from the same conversation

Two earlier directions the owner set aside when he revised the aim on 2026-11-29. They are
recorded so they are not lost; neither was planned in detail.

- **A net as the lone observer of a geometric world.** A small net raised inside a simulated
  world, made to pass what it knows through a few numbers, with a formula search over those
  numbers. The first world suggested: a surface with one hidden curvature, where the net sees
  triangles and must predict a third side.
- **A small prover.** A world that generates true geometric statements by measurement, and a
  net trained from scratch to prove them in a small language that is a strict subset of Lean.
  Proofs would be made by running the allowed steps forward at random. The new part would be
  worlds with no textbook, and an observer that chooses its own axioms.
