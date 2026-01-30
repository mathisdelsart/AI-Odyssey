#!/usr/bin/env python3
"""
Sudoku Solver using Constraint Programming (PyCSP3)

Solves a 9x9 Sudoku puzzle using constraint satisfaction.

Usage:
    python sudoku.py [instance_file]

If no instance file is provided, uses a built-in example puzzle.

Example:
    python sudoku.py
    python sudoku.py instances/sudoku01.txt
"""

import sys
from pycsp3 import *


def read_sudoku(filename):
    """Read a Sudoku grid from a file (9 lines of 9 digits, 0 = empty)."""
    with open(filename, 'r') as f:
        return [[int(c) for c in line.strip()] for line in f if line.strip()]


def print_grid(grid):
    """Print the Sudoku grid in a readable format."""
    for i, row in enumerate(grid):
        if i > 0 and i % 3 == 0:
            print("-" * 21)
        line = ""
        for j, val in enumerate(row):
            if j > 0 and j % 3 == 0:
                line += " | "
            line += f" {val}"
        print(line)


def solve_sudoku(clues):
    """Solve a Sudoku puzzle using constraint programming."""
    # x[i][j] is the value at row i and col j
    x = VarArray(size=[9, 9], dom=range(1, 10))

    satisfy(
        # Each row contains all different values
        [AllDifferent(x[i]) for i in range(9)],

        # Each column contains all different values
        [AllDifferent(x[:, j]) for j in range(9)],

        # Each 3x3 subgrid contains all different values
        [AllDifferent(x[i:i + 3, j:j + 3]) for i in [0, 3, 6] for j in [0, 3, 6]],

        # Respect the given clues
        [x[i][j] == clues[i][j] for i in range(9) for j in range(9) if clues[i][j] > 0]
    )

    if solve(solver=CHOCO) is SAT:
        # values(x) returns a flat list, convert it to 9x9 grid
        flat_solution = values(x)
        solution = [[flat_solution[i * 9 + j] for j in range(9)] for i in range(9)]
        clear()
        return solution
    else:
        clear()
        return None


# Default puzzle (if no file provided)
DEFAULT_PUZZLE = [
    [0, 2, 0, 5, 0, 1, 0, 9, 0],
    [8, 0, 0, 2, 0, 3, 0, 0, 6],
    [0, 3, 0, 0, 6, 0, 0, 7, 0],
    [0, 0, 1, 0, 0, 0, 6, 0, 0],
    [5, 4, 0, 0, 0, 0, 0, 1, 9],
    [0, 0, 2, 0, 0, 0, 7, 0, 0],
    [0, 9, 0, 0, 3, 0, 0, 8, 0],
    [2, 0, 0, 8, 0, 4, 0, 0, 7],
    [0, 1, 0, 9, 0, 7, 0, 6, 0]
]


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print("Sudoku Solver (Constraint Programming)")
        print()
        print("Usage: python sudoku.py [instance_file]")
        print()
        print("If no file is provided, uses a built-in example puzzle.")
        sys.exit(1)

    if len(sys.argv) == 2:
        filepath = sys.argv[1]
        try:
            clues = read_sudoku(filepath)
            print(f"Solving Sudoku from {filepath}...")
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found")
            sys.exit(1)
    else:
        clues = DEFAULT_PUZZLE
        print("Solving built-in example puzzle...")

    print("\nInput:")
    print_grid(clues)
    print()

    solution = solve_sudoku(clues)

    if solution:
        print("Solution found!\n")
        print_grid(solution)
    else:
        print("No solution exists")