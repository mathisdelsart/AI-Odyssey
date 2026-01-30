<div align="center">

# Informed Search

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![AIMA](https://img.shields.io/badge/AIMA-Search-orange?style=flat)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat)

**Informed search algorithms and local search applied to constraint satisfaction problems.**

[Problems](#problems) • [Structure](#structure) • [Quick Start](#quick-start) • [Algorithms](#algorithms)

</div>

---

## About

This project implements two classic constraint satisfaction problems using different search strategies:

- **N-Amazons**: Place N amazons on an NxN board (queen + knight moves)
- **Sudoku**: Solve 9x9 puzzles using simulated annealing

---

## Problems

### N-Amazons

An amazon combines the moves of a queen and a knight. The goal is to place N amazons on an NxN board such that no two attack each other.

Constraints:
- No two amazons in the same row/column
- No two amazons on the same diagonal
- No two amazons in knight-move positions (L-shapes: 2×3, 3×2, 1×4, 4×1)

> Note: N-Amazons is more constrained than N-Queens. Solutions exist for N ≥ 10.

### Sudoku

Classic 9×9 Sudoku solved using **simulated annealing** optimization. The algorithm minimizes conflicts by iteratively improving a random initial solution.

---

## Structure

```
informed-search/
├── namazon.py          # N-Amazons solver (BFS/DFS/A*)
├── sudoku.py           # Sudoku solver (Simulated Annealing)
│
├── aima/               # AIMA search library
│   ├── __init__.py
│   ├── search.py       # Search algorithms
│   └── utils.py        # Utilities
│
└── instances/          # Sudoku test instances
    ├── i01
    ├── i02
    └── ...
```

| File | Description |
|------|-------------|
| `namazon.py` | N-Amazons problem using graph search algorithms |
| `sudoku.py` | Sudoku solver using simulated annealing |
| `aima/` | AIMA Python library (Problem, Node, search functions) |

---

## Quick Start

### N-Amazons

```bash
# Solve for a 10x10 board
python namazon.py 10

# Solve for a 12x12 board
python namazon.py 12
```

Output:
```
Solving N-Amazons for N=10...

Solution found in 10 moves:

#####A####
A#########
######A###
...
```

### Sudoku

```bash
# Solve a Sudoku instance
python sudoku.py instances/i01
```

Output:
```
Solving Sudoku from instances/i01...

529316847
136847259
...

Solution found!
```

---

## Algorithms

### N-Amazons (Graph Search)

| Algorithm | Description |
|-----------|-------------|
| `breadth_first_graph_search` | BFS with visited states (default) |
| `depth_first_graph_search` | DFS with visited states |
| `astar_search` | A* with conflict-based heuristic |

### Sudoku (Local Search)

| Algorithm | Description |
|-----------|-------------|
| `simulated_annealing` | Probabilistic optimization with cooling schedule |

The simulated annealing approach:
1. Fill empty cells randomly
2. Iteratively swap values to reduce conflicts
3. Accept worse solutions with decreasing probability (temperature)

---

## Instance Format

### Sudoku

9 lines of 9 digits, where `0` represents empty cells:

```
003020600
900305001
001806400
...
```

---

## Author

**Mathis Delsart** — [GitHub](https://github.com/mathisdelsart)
