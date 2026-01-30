<div align="center">

# Constraint Programming

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![PyCSP3](https://img.shields.io/badge/PyCSP3-CP-purple?style=flat)
![SAT](https://img.shields.io/badge/SAT-Solver-orange?style=flat)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat)

**Constraint satisfaction problems solved using CP and SAT solvers.**

[Problems](#problems) • [Structure](#structure) • [Quick Start](#quick-start) • [Methods](#methods)

</div>

---

## About

This project implements three classic constraint satisfaction problems using different solving techniques:

- **Sudoku**: 9×9 puzzle solver using PyCSP3 (CHOCO solver)
- **N-Amazons**: Placement problem solved with both CP and SAT approaches
- **Graph Coloring**: Graph coloring using propositional logic and MiniSat
- **Propositional Logic**: Truth table evaluation and satisfiability checking

---

## Problems

### Sudoku

Classic 9×9 Sudoku solved using **constraint programming** with PyCSP3. The solver uses the CHOCO backend to find solutions satisfying:
- Each row contains digits 1-9 (all different)
- Each column contains digits 1-9 (all different)
- Each 3×3 subgrid contains digits 1-9 (all different)

### N-Amazons

An amazon combines the moves of a queen and a knight. The goal is to place N amazons on an NxN board such that no two attack each other.

Constraints:
- No two amazons in the same row/column
- No two amazons on the same diagonal
- No two amazons in knight-move positions (L-shapes: 2×3, 3×2, 1×4, 4×1)

Two implementations:
- **CP version** (`amazons_cp.py`): Uses PyCSP3 with constraint modeling
- **SAT version** (`amazons-propositional-logic/`): Reduces to SAT and uses MiniSat

### Graph Coloring

Given a graph and a number of colors, assign colors to vertices such that no two adjacent vertices share the same color. Solved using:
- Propositional logic reduction to CNF
- MiniSat solver for satisfiability checking

### Propositional Logic

Evaluates Boolean expressions and finds all satisfying interpretations:
- Expression 1: `¬(A ∧ B) ∨ (¬B ∧ C)`
- Expression 2: `¬(¬A ∨ B) ∨ C`
- Expression 3: `(A ∨ ¬B) ∧ (B ∨ ¬C) ∧ ¬(¬D ∨ ¬A)`

---

## Structure

```
constraint-programming/
├── sudoku.py                       # Sudoku solver (PyCSP3)
├── amazons_cp.py                   # N-Amazons solver (PyCSP3)
├── propositional_logic.py          # Boolean expression evaluator
│
├── amazons-propositional-logic/    # N-Amazons SAT solver
│   ├── amazons_sat.py              # Main solver script
│   ├── solve_mac.py / solve_linux.py
│   ├── clause.py                   # CNF clause representation
│   ├── minisat.py                  # MiniSat wrapper
│   └── minisat{Mac,Linux}          # MiniSat binaries
│
├── graph-coloring-propositional-logic/
│   ├── graph_coloring.py           # Graph coloring SAT solver
│   ├── solve_mac.py / solve_linux.py
│   ├── clause.py                   # CNF clause representation
│   ├── minisat.py                  # MiniSat wrapper
│   └── minisat{Mac,Linux}          # MiniSat binaries
│
└── instances/                      # Test instances
    ├── i0
    ├── i1
    ├── i2
    ├── i3-unsat
    └── i4-unsat
```

| File | Description |
|------|-------------|
| `sudoku.py` | Sudoku solver using PyCSP3 constraint programming |
| `amazons_cp.py` | N-Amazons using constraint satisfaction (PyCSP3) |
| `propositional_logic.py` | Truth table generator and SAT checker |
| `amazons-propositional-logic/` | N-Amazons reduced to SAT problem |
| `graph-coloring-propositional-logic/` | Graph coloring via SAT solver |

---

## Quick Start

### Prerequisites

```bash
# Install PyCSP3 for constraint programming
pip install pycsp3

# PyCSP3 requires a backend solver (CHOCO is recommended)
# CHOCO is automatically downloaded on first use
```

### Sudoku

```bash
# Solve a built-in example
python sudoku.py

# Solve from a file (9 lines of 9 digits, 0 = empty)
python sudoku.py instances/sudoku01.txt
```

Output:
```
Solving built-in example puzzle...

Input:
 0 2 0 |  5 0 1 |  0 9 0
 8 0 0 |  2 0 3 |  0 0 6
 ...

Solution found!

 4 2 6 |  5 7 1 |  3 9 8
 8 5 7 |  2 9 3 |  1 4 6
 ...
```

### N-Amazons (CP)

```bash
# Solve an instance file
python amazons_cp.py instances/i0
```

The instance file format:
```
N K
x1 y1
x2 y2
...
```
- `N`: board size (N×N)
- `K`: number of pre-placed amazons
- Followed by K lines with positions

### N-Amazons (SAT)

```bash
cd amazons-propositional-logic

# macOS
python solve_mac.py ../instances/i0

# Linux
python solve_linux.py ../instances/i0
```

### Graph Coloring (SAT)

```bash
cd graph-coloring-propositional-logic

# macOS
python solve_mac.py ../instances/i0

# Linux
python solve_linux.py ../instances/i0
```

The instance file format:
```
N M C
u1 v1
u2 v2
...
```
- `N`: number of vertices
- `M`: number of edges
- `C`: number of colors
- Followed by M lines with edges (u, v)

### Propositional Logic

```bash
# Evaluate expression 1
python propositional_logic.py 1

# Evaluate expression 2 (default)
python propositional_logic.py 2

# Evaluate expression 3
python propositional_logic.py 3
```

Output:
```
Evaluating: ¬(¬A ∨ B) ∨ C

Truth Table:
A B C D | Result
--------|--------
0 0 0 0 | 1
0 0 0 1 | 1
...

Found 12 satisfying interpretations out of 16 possible
```

---

## Methods

### Constraint Programming (PyCSP3)

PyCSP3 provides a high-level modeling language for constraint satisfaction:

```python
# Define variables with domains
x = VarArray(size=[9, 9], dom=range(1, 10))

# Define constraints
satisfy(
    [AllDifferent(x[i]) for i in range(9)],  # Row constraints
    [AllDifferent(x[:, j]) for j in range(9)]  # Column constraints
)

# Solve with a backend solver (CHOCO)
if solve(solver=CHOCO) is SAT:
    solution = values(x)
```

### SAT Solving (MiniSat)

Problems are reduced to Boolean satisfiability:

1. **Encode problem as CNF** (Conjunctive Normal Form)
2. **Use MiniSat** to find satisfying assignments
3. **Decode solution** back to problem domain

Example CNF clause for "at most one":
```python
# At most one of x1, x2, x3 is true
clauses = [
    [-x1, -x2],  # Not both x1 and x2
    [-x1, -x3],  # Not both x1 and x3
    [-x2, -x3]   # Not both x2 and x3
]
```

---

## Performance

The choice between CP and SAT depends on the problem structure:

| Method | Best For | Pros | Cons |
|--------|----------|------|------|
| **CP (PyCSP3)** | Problems with complex constraints | Expressive modeling, efficient propagation | Requires backend solver |
| **SAT (MiniSat)** | Problems reducible to Boolean logic | Fast on structured problems, complete | Manual encoding, less intuitive |

---

## Author

**Mathis Delsart** — [GitHub](https://github.com/mathisdelsart)