<div align="center">

# Adversarial Search - Shobu

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green?style=flat)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat)

**Adversarial search algorithms applied to the strategic board game Shobu.**

[About](#about) • [Structure](#structure) • [Quick Start](#quick-start) • [Agents](#agents) • [Game Rules](#game-rules)

</div>

---

## About

This project implements various **adversarial search algorithms** for the abstract strategy board game **Shobu**. Players compete by moving stones across four interconnected boards, combining passive and active moves to push opponent stones off the boards.

Implemented agents:
- **Random Agent** — Baseline with random move selection
- **Alpha-Beta Agent** — Minimax with alpha-beta pruning
- **UCT Agent** — Monte Carlo Tree Search with UCT selection
- **Contest Agent** — Custom intelligent agent (to implement)
- **Human Agent** — Interactive player via GUI

---

## Game Rules

### Shobu Overview

Shobu is a two-player abstract strategy game played on **4 boards** (2 light, 2 dark), each 4×4. Players start with **4 stones per board** (16 stones total).

### How to Play

Each turn consists of **two moves**:

1. **Passive Move**: Push your own stones on a board (light or dark)
2. **Active Move**: Push your own stones on the corresponding opposite-colored board, in the same direction and distance

### Winning Conditions

- Push **all opponent stones off any single board**
- Opponent cannot make a legal move

### Move Constraints

- Both moves must be in the **same direction** (8 directions: ↑↓←→↖↗↙↘)
- Both moves must be the **same length** (1 or 2 spaces)
- Stones can push other stones (yours or opponent's) off the board
- Cannot push more than **1 stone** per move

---

## Structure

```
adversarial-search/
├── main.py                # Main game runner and CLI
│
├── game/                  # Game engine
│   ├── __init__.py
│   ├── shobu.py           # Game rules, state, and logic
│   ├── interface.py       # Pygame GUI
│   └── logs.py            # Game logging/replay utilities
│
├── agents/                # AI agents
│   ├── agent.py           # Base agent class
│   ├── random_agent.py    # Random move selection
│   ├── alphabeta_agent.py # Alpha-Beta pruning
│   ├── uct_agent.py       # Monte Carlo Tree Search (MCTS)
│   ├── contest_agent.py   # **Custom agent (implement here)**
│   └── human_agent.py     # Human player interface
│
├── figs/                  # Generated plots
└── report/                # LaTeX report
```

| File | Description |
|------|-------------|
| `main.py` | Game runner with CLI for matches, replays, and batch testing |
| `game/shobu.py` | Core game logic (state representation, action generation, terminal checks) |
| `game/interface.py` | Pygame visualization for human play and debugging |
| `agents/contest_agent.py` | **Custom agent to implement** |

---

## Quick Start

### Prerequisites

```bash
pip install pygame
```

### Play Against Your Agent

```bash
# Human (white) vs your agent (black) with GUI
python main.py -w human -b agent -d
```

### Run Agent Matches

```bash
# Alpha-Beta (white) vs MCTS (black)
python main.py -w alphabeta -b mcts

# Run 100 games between agents
python main.py -w alphabeta -b mcts -n 100
```

### Record and Replay Games

```bash
# Record a game
python main.py -w human -b agent -d -l game.log

# Replay from turn 42 with 1-second delay
python main.py -r game.log -dt 1 -st 42 -d
```

### Command-Line Options

| Option | Description |
|--------|-------------|
| `-w, --white` | White player: `random`, `alphabeta`, `mcts`, `agent`, `human` |
| `-b, --black` | Black player: `random`, `alphabeta`, `mcts`, `agent`, `human` |
| `-t, --time` | Time limit per player in seconds (default: 600) |
| `-d, --display` | Show Pygame GUI |
| `-l, --logs` | Save game to log file |
| `-r, --replay` | Replay game from log file |
| `-dt, --delay_time` | Delay between moves in replay (seconds) |
| `-st, --start_turn` | Start replay from specific turn |
| `-n, --n` | Run N games and report statistics |

---

## Agents

### Random Agent

Selects moves uniformly at random from legal actions.

**Use case**: Baseline for performance comparison

### Alpha-Beta Agent

Implements **minimax with alpha-beta pruning** to search the game tree efficiently.

**Parameters**:
- Depth limit: 3 (default)
- Evaluation function: material count and positional heuristics

### UCT Agent

Uses **Monte Carlo Tree Search (MCTS)** with Upper Confidence bounds for Trees (UCT) selection.

**Parameters**:
- Number of simulations: 500 (default)
- Exploration constant: √2

### Contest Agent (To Implement)

**File**: `agents/contest_agent.py`

Implement your custom agent by extending the `Agent` base class and overriding the `play(state, remaining_time)` method.

**Example skeleton**:

```python
class AI(Agent):
    def __init__(self, player, game):
        self.player = player
        self.game = game
    
    def play(self, state, remaining_time):
        # Implement your strategy here
        actions = self.game.actions(state)
        # ... your algorithm ...
        return best_action
```

### Human Agent

Provides an interactive GUI for human players to select moves by clicking on stones and target positions.

---

## Performance Comparison

Run batch tests to compare agents:

```bash
# 50 games: Alpha-Beta vs MCTS
python main.py -w alphabeta -b mcts -n 50
```

Example output:
```
White : 0.64, Black : 0.32, Draw : 0.04, mean number of moves : 47.2
```

---

## Log Format

Game logs store moves for replay and analysis:

```
<turn>:<passive_board>:<passive_stone>:<active_board>:<active_stone>:<direction>:<length>
```

Example:
```
0:0:12:2:8:4:2
1:1:5:3:7:-4:1
```

---

## Author

**Mathis Delsart** — [GitHub](https://github.com/mathisdelsart)