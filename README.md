# kenken-solver

A KenKen solver - built entirely from scratch - fills an NxN Latin
square by backtracking while satisfying every "cage": a group of
cells whose values, combined with a given operation, must produce a
target number.

## Decisions worth knowing

- **A cage is only checked once fully filled**: its arithmetic
  constraint can only be evaluated once every one of its cells has
  a value, so after each cell placement, every cage that cell
  belongs to is checked only if all its cells now happen to be
  filled - an incomplete cage is treated as not-yet-violated and
  the search moves on.
- **Subtraction and division cages are two-cell only**: "the
  difference" or "the quotient" of more than two numbers isn't a
  single well-defined operation the way sum and product are. For a
  2-cell cage, both orderings (`a - b`/`b - a`, `a / b`/`b / a`) are
  tried, since the puzzle doesn't record which cell is the minuend
  or dividend.
- **Cell-by-cell backtracking in row-major order**: the standard
  Latin-square backtracking approach, with each cage check acting
  as additional pruning beyond simple row/column distinctness.

## Usage

```python
from kenken_solver import solve

cages = [
    {"cells": [(0, 0), (0, 1)], "op": "+", "target": 3},
    {"cells": [(0, 2), (0, 3)], "op": "*", "target": 12},
    ...
]
solve(4, cages)
```

## Tests

`pytest` (4 tests, covering all four operations, a single-cell
cage, and a larger 5x5 puzzle) plus an end-to-end demo: a classic
4x4 puzzle exercising +, -, *, and /, a 5x5 puzzle, and an
impossible cage target.

- `test_a_4x4_puzzle_exercising_all_four_operations_is_solved` is
  the strongest available correctness check - cages derived from a
  known-valid Latin square guarantee a solution exists, and the
  result is independently re-validated against both the Latin
  square rule and every cage's arithmetic.

## Known limitations

- Does not detect or report whether a puzzle has multiple valid
  solutions - returns the first one backtracking finds, same as a
  well-formed KenKen puzzle is meant to have exactly one anyway.
- Pure backtracking with cage checks as the only pruning - no
  additional constraint-propagation heuristics (such as pre-computing
  each cage's possible value combinations) - fine for the puzzle
  sizes this project targets but would be slower on much larger
  boards.
