<div align="center">

# Pacman Search Algorithms

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green?style=flat)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat)

**Uninformed search algorithms applied to a Pacman-style pathfinding problem.**

[Features](#features) • [Structure](#structure) • [Quick Start](#quick-start) • [Evaluation](#evaluation) • [Visualization](#visualization)

</div>

---

## About

This project implements and compares classical **uninformed search algorithms** on a grid-based Pacman problem. The goal is to find the optimal path for Pacman to collect all fruits (`F`) on the map while avoiding walls (`#`).

Implemented algorithms:
- **BFS (Graph)** — Breadth-First Search with visited states
- **BFS (Tree)** — Breadth-First Search without cycle detection
- **DFS (Graph)** — Depth-First Search with visited states
- **IDS** — Iterative Deepening Search

---

## Features

- Modular problem definition using AIMA's `Problem` class
- Multiple search algorithms for comparison
- Automated benchmarking across 10 instances
- Performance visualization with variance plots
- Interactive Pygame visualization of solution paths

---

## Structure

```
search-algorithms/
├── pacman.py           # Main solver + problem definition
├── evaluate.sh         # Benchmark script (exports to CSV)
├── plot.py             # Generate comparison plots
│
├── aima_python3/       # AIMA search library
│   ├── search.py
│   └── utils.py
│
├── instances/          # Test instances (i01 to i10)
│   ├── i01
│   ├── i02
│   └── ...
│
├── csv-evaluation/     # Benchmark results
│   ├── BFS-Graph.csv
│   ├── BFS-Tree.csv
│   ├── DFS-Graph.csv
│   └── IDS.csv
│
└── figs/               # Generated plots
    ├── execution-time.pdf
    └── explored-nodes.pdf
```

| File | Description |
|------|-------------|
| `pacman.py` | Problem modeling (State, Actions, Goal) + CLI solver |
| `evaluate.sh` | Runs solver on all instances, exports metrics to CSV |
| `plot.py` | Generates PDF comparison plots with variance |

---

## Quick Start

### Prerequisites

```bash
pip install pandas matplotlib pygame
```

### Run a single instance

```bash
python pacman.py instances/i01
```

### Change algorithm

Edit `pacman.py` and uncomment the desired algorithm:

```python
# node, nb_explored, remaining_nodes = breadth_first_graph_search(problem)
node, nb_explored, remaining_nodes = depth_first_graph_search(problem)
# node, nb_explored, remaining_nodes = iterative_deepening_search(problem)
```

---

## Evaluation

Run the benchmark on all instances:

```bash
# Change algorithm in pacman.py first, then:
./evaluate.sh csv-evaluation/BFS-Graph.csv
```

This generates a CSV with:
- `Instance` — Instance name
- `Time` — Execution time (seconds)
- `ExploredNodes` — Number of nodes expanded

---

## Visualization

### Generate comparison plots

```bash
python plot.py
```

Outputs to `figs/`:
- `execution-time.pdf` — Runtime comparison (log scale)
- `explored-nodes.pdf` — Nodes explored comparison (log scale)

Both plots include variance bands for visual clarity.

---

## Instance Format

Each instance file follows this format:

```
<rows> <cols>
<grid line 1>
<grid line 2>
...
```

Symbols:
- `#` — Wall
- `.` — Empty cell
- `P` — Pacman (start)
- `F` — Fruit (goal)

---

## Author

**Mathis Delsart** — [GitHub](https://github.com/mathisdelsart)