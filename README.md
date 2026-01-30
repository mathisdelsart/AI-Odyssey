<div align="center">

# AI Odyssey

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Algorithms-FF6B6B?style=flat)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat)

**A comprehensive journey through AI search algorithms — from uninformed search to adversarial game-playing agents.**

[Projects](#projects) • [Quick Start](#quick-start) • [Technologies](#technologies)

---

</div>

## About

This repository contains implementations of fundamental AI algorithms across four domains: **search**, **optimization**, **constraint satisfaction**, and **adversarial reasoning**. Each project demonstrates core concepts with practical applications — from solving Sudoku to building intelligent game agents.

---

## Projects

### [Search Algorithms](search-algorithms/)

**Uninformed search algorithms applied to Pacman pathfinding.**

- BFS (Graph & Tree), DFS, Iterative Deepening
- Performance benchmarking and visualization
- Pygame-based solution rendering

### [Informed Search](informed-search/)

**Heuristic search and local optimization for constraint problems.**

- A* search for N-Amazons placement
- Simulated Annealing for Sudoku solving
- AIMA-based problem modeling

### [Constraint Programming](constraint-programming/)

**Declarative problem solving using CP and SAT solvers.**

- PyCSP3 for Sudoku and N-Amazons
- SAT reduction with MiniSat
- Graph coloring and propositional logic

### [Adversarial Search](adversarial-search/)

**Game-playing AI agents for the board game Shobu.**

- Minimax with Alpha-Beta pruning
- Monte Carlo Tree Search (MCTS/UCT)
- Custom agent framework with GUI

---

## Quick Start

Each project is self-contained with its own README. Get started quickly:

```bash
# Uninformed Search - Pacman
cd search-algorithms && python pacman.py instances/i01

# Informed Search - Sudoku
cd informed-search && python sudoku.py instances/i01

# Constraint Programming - Sudoku
cd constraint-programming && python sudoku.py

# Adversarial Search - Play Shobu
cd adversarial-search && python main.py -w human -b agent -d
```

---

## Technologies

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core implementation language |
| **Pygame** | Game visualization and human play |
| **PyCSP3** | Constraint programming framework |
| **MiniSat** | SAT solver for propositional logic |
| **AIMA** | AI algorithms library |
| **Matplotlib** | Performance plotting and analysis |

---

## Repository Structure

```
AI-Odyssey/
├── search-algorithms/      # Uninformed search (BFS, DFS, IDS)
├── informed-search/        # A*, simulated annealing
├── constraint-programming/ # CP (PyCSP3) and SAT (MiniSat)
├── adversarial-search/     # Minimax, Alpha-Beta, MCTS
├── .gitignore              # Git ignore rules
└── README.md               # Project overview and instructions
```

Each folder contains:
- Full implementation with documentation
- Test instances and benchmarks
- Detailed README with examples
- LaTeX technical reports

---

## Author

<div align="center">

<table>
  <tr>
    <td width="180" align="left">
      <img src="https://img.shields.io/badge/GitHub-mathisdelsart-black?logo=github" valign="middle"/>
    </td>
    <td align="left">
      <strong>Mathis DELSART</strong>
    </td>
  </tr>
</table>

</div>

## License

This project is developed for academic purposes as part of university coursework.

---

<div align="center">

**Built for LINFO1361 - Artificial Intelligence @ UCLouvain** (Universite catholique de Louvain).

</div>