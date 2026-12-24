"""A KenKen solver - built from scratch - fills an NxN Latin
square (each digit 1..N exactly once per row and column) by
backtracking, while also satisfying every "cage": a group of cells
whose values, combined with a given arithmetic operation, must
produce a target number.

## Checking a cage only once it's completely filled

A cage's arithmetic constraint (sum, product, difference, or
quotient hitting its target) can only be evaluated once every cell
in that cage has a value - checking it earlier would either be
meaningless or require guessing what the still-empty cells might
become. So cells are filled one at a time in row-major order, and
after each placement, every cage that cell belongs to is checked
only if all of that cage's cells now happen to be filled; an
incomplete cage is treated as not-yet-violated and the search moves
on.

## Why subtraction and division cages only work for two cells

KenKen's subtraction and division cages are conventionally defined
for exactly two cells, since "the difference" or "the quotient" of
more than two numbers isn't a single well-defined operation the way
sum and product are (there's no canonical order to subtract or
divide three or more numbers in). For a 2-cell cage, both orderings
are tried (`a - b` and `b - a`, or `a / b` and `b / a`), since the
puzzle doesn't record which cell is the minuend or dividend.
"""

from __future__ import annotations

__all__ = ["solve"]


def _cage_value(op, values):
    if op == "+":
        return sum(values)
    if op == "*":
        product = 1
        for v in values:
            product *= v
        return product
    if op == "-":
        a, b = values
        return abs(a - b)
    if op == "/":
        a, b = values
        lo, hi = min(a, b), max(a, b)
        return hi / lo if lo != 0 else None
    raise ValueError(f"unknown operation: {op!r}")


def _cage_satisfied(cage, grid):
    values = [grid[r][c] for r, c in cage["cells"]]
    if any(v is None for v in values):
        return True
    return _cage_value(cage["op"], values) == cage["target"]


def solve(n, cages):
    """`cages` is a list of `{"cells": [(row, col), ...], "op":
    "+"|"-"|"*"|"/", "target": number}`. Returns the solved `n`x`n`
    grid (list of lists), or `None` if unsolvable."""
    grid = [[None] * n for _ in range(n)]
    cages_by_cell = {}
    for cage in cages:
        for cell in cage["cells"]:
            cages_by_cell.setdefault(cell, []).append(cage)

    cells_in_order = [(r, c) for r in range(n) for c in range(n)]

    def backtrack(index):
        if index == len(cells_in_order):
            return True

        r, c = cells_in_order[index]
        for value in range(1, n + 1):
            if any(grid[r][cc] == value for cc in range(n)):
                continue
            if any(grid[rr][c] == value for rr in range(n)):
                continue

            grid[r][c] = value
            if all(_cage_satisfied(cage, grid) for cage in cages_by_cell.get((r, c), [])):
                if backtrack(index + 1):
                    return True
            grid[r][c] = None

        return False

    if backtrack(0):
        return [row[:] for row in grid]
    return None
