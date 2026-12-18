# futoshiki-solver

A fast exact Futoshiki solver in Python 3.13. Reads a batch of puzzles from `/input/<id>.in`,
writes solved grids to `/output/<id>.out`. Also works on stdin/stdout for local testing.

Constraint propagation on row/column bitmasks plus inequality pruning, with a
most-constrained-cell-first backtracking search.

Entered in make.fun's Futoshiki Blitz bounty.
