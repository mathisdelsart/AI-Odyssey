#!/usr/bin/env python3
"""
Propositional Logic Truth Table Generator

Evaluates propositional logic expressions and finds all satisfying interpretations.

Usage:
    python propositional_logic.py [expression_number]

Arguments:
    expression_number    1, 2, or 3 (default: 2)

Expressions:
    1: ¬(A ∧ B) ∨ (¬B ∧ C)
    2: ¬(¬A ∨ B) ∨ C
    3: (A ∨ ¬B) ∧ (B ∨ ¬C) ∧ ¬(¬D ∨ ¬A)

Example:
    python propositional_logic.py 1
"""

import sys
from itertools import product


# Expression 1: ¬(A ∧ B) ∨ (¬B ∧ C)
def evaluate_expression_1(A, B, C, D):
    return not (A and B) or (not B and C)


# Expression 2: ¬(¬A ∨ B) ∨ C
def evaluate_expression_2(A, B, C, D):
    return not (not A or B) or C


# Expression 3: (A ∨ ¬B) ∧ (B ∨ ¬C) ∧ ¬(¬D ∨ ¬A)
def evaluate_expression_3(A, B, C, D):
    return (A or not B) and (B or not C) and not (not D or not A)


EXPRESSIONS = {
    1: (evaluate_expression_1, "¬(A ∧ B) ∨ (¬B ∧ C)"),
    2: (evaluate_expression_2, "¬(¬A ∨ B) ∨ C"),
    3: (evaluate_expression_3, "(A ∨ ¬B) ∧ (B ∨ ¬C) ∧ ¬(¬D ∨ ¬A)")
}


def find_satisfying_interpretations(expr_num, verbose=True):
    """Find all interpretations that satisfy the given expression."""
    if expr_num not in EXPRESSIONS:
        raise ValueError(f"Expression {expr_num} not found")

    evaluate_fn, formula = EXPRESSIONS[expr_num]
    satisfying = []

    for values in product([True, False], repeat=4):
        A, B, C, D = values
        if evaluate_fn(A, B, C, D):
            satisfying.append((A, B, C, D))
            if verbose:
                print(f"  A={int(A)}, B={int(B)}, C={int(C)}, D={int(D)}")

    return satisfying


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print("Propositional Logic Truth Table Generator")
        print()
        print("Usage: python propositional_logic.py [expression_number]")
        print()
        print("Arguments:")
        print("  expression_number    1, 2, or 3 (default: 2)")
        print()
        print("Expressions:")
        print("  1: ¬(A ∧ B) ∨ (¬B ∧ C)")
        print("  2: ¬(¬A ∨ B) ∨ C")
        print("  3: (A ∨ ¬B) ∧ (B ∨ ¬C) ∧ ¬(¬D ∨ ¬A)")
        sys.exit(1)

    # Default to expression 2
    expr_num = 2

    if len(sys.argv) == 2:
        try:
            expr_num = int(sys.argv[1])
            if expr_num not in EXPRESSIONS:
                print(f"Error: Expression must be 1, 2, or 3 (got {expr_num})")
                sys.exit(1)
        except ValueError:
            print(f"Error: '{sys.argv[1]}' is not a valid integer")
            sys.exit(1)

    _, formula = EXPRESSIONS[expr_num]
    print(f"Expression {expr_num}: {formula}")
    print()
    print("Satisfying interpretations:")

    satisfying = find_satisfying_interpretations(expr_num)

    print()
    print(f"Total: {len(satisfying)} satisfying interpretation(s)")