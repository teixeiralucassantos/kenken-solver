from kenken_solver import solve


def _validate(grid, n, cages):
    if grid is None:
        return False
    for i in range(n):
        if sorted(grid[i]) != list(range(1, n + 1)):
            return False
        if sorted(grid[r][i] for r in range(n)) != list(range(1, n + 1)):
            return False
    for cage in cages:
        values = [grid[r][c] for r, c in cage["cells"]]
        op = cage["op"]
        if op == "+":
            if sum(values) != cage["target"]:
                return False
        elif op == "*":
            product = 1
            for v in values:
                product *= v
            if product != cage["target"]:
                return False
        elif op == "-":
            if abs(values[0] - values[1]) != cage["target"]:
                return False
        elif op == "/":
            a, b = values
            lo, hi = min(a, b), max(a, b)
            if hi / lo != cage["target"]:
                return False
    return True


class TestSolvingWithAllOperations:
    def test_a_4x4_puzzle_exercising_all_four_operations_is_solved(self):
        """Cages derived from a known-valid 4x4 Latin square,
        covering +, -, *, and / so every operation type is
        genuinely exercised end to end."""
        n = 4
        cages = [
            {"cells": [(0, 0), (0, 1)], "op": "+", "target": 3},
            {"cells": [(0, 2), (0, 3)], "op": "*", "target": 12},
            {"cells": [(1, 0), (1, 1)], "op": "-", "target": 1},
            {"cells": [(1, 2), (1, 3)], "op": "/", "target": 2},
            {"cells": [(2, 0), (2, 1), (2, 2), (2, 3)], "op": "+", "target": 10},
            {"cells": [(3, 0), (3, 1)], "op": "+", "target": 7},
            {"cells": [(3, 2), (3, 3)], "op": "+", "target": 3},
        ]
        result = solve(n, cages)
        assert _validate(result, n, cages)


class TestUnsolvablePuzzles:
    def test_a_cage_target_outside_the_possible_range_is_unsolvable(self):
        cages = [{"cells": [(0, 0), (0, 1)], "op": "+", "target": 100}]
        assert solve(4, cages) is None


class TestSingleCellCage:
    def test_a_single_cell_cage_pins_that_cell_to_an_exact_value(self):
        cages = [{"cells": [(0, 0)], "op": "+", "target": 3}]
        result = solve(4, cages)
        assert result is not None
        assert result[0][0] == 3
        assert _validate(result, 4, cages)


class TestLargerPuzzle:
    def test_a_5x5_puzzle_with_mixed_cages_is_solved(self):
        n = 5
        cages = [
            {"cells": [(0, 0), (1, 0)], "op": "+", "target": 3},
            {"cells": [(0, 1), (0, 2)], "op": "*", "target": 6},
            {"cells": [(0, 3), (0, 4)], "op": "-", "target": 1},
            {"cells": [(1, 1), (1, 2), (1, 3), (1, 4)], "op": "+", "target": 13},
            {"cells": [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)], "op": "+", "target": 15},
            {"cells": [(3, 0), (3, 1)], "op": "/", "target": 1.25},
            {"cells": [(3, 2), (3, 3), (3, 4)], "op": "+", "target": 6},
            {"cells": [(4, 0), (4, 1), (4, 2)], "op": "+", "target": 8},
            {"cells": [(4, 3), (4, 4)], "op": "+", "target": 7},
        ]
        result = solve(n, cages)
        assert _validate(result, n, cages)
