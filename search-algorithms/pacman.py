#!/usr/bin/env python3
"""
Pacman Search Problem

This module implements the Pacman problem as a search problem compatible
with AIMA's search algorithms. Pacman must collect all fruits (F) on the grid.

Usage:
    python pacman.py <instance_file>
"""

import time
import sys

from aima_python3.search import *


class Pacman(Problem):
    """
    Pacman search problem.

    Extends the AIMA Problem class to define:
    - Initial state: Pacman's starting position with all fruits
    - Actions: Valid moves (sliding until hitting a wall)
    - Result: New state after a move
    - Goal test: All fruits collected
    """

    def actions(self, state):
        """
        Return possible actions (moves) for the given state.

        Pacman can slide in 4 directions until hitting a wall.
        Each valid cell along the path is a possible action.
        """

        nbRows, nbCols = state.shape

        # Add this attribute to the state class to avoid finding the position of the pacman at each state.
        row_pac, col_pac = state.pos_pacman

        result = []
        
        # Search for the possible moves in the 4 directions (up, down, left, right) and add them to the result list.
        # If a wall is encountered, stop the search in the corresponding direction.

        # Right move
        for k in range(1, nbCols - col_pac):
            if (state.grid[row_pac][col_pac + k] == "#"):
                break
            else:
                result.append((row_pac, col_pac + k))

        # Left move
        for k in range(1, col_pac + 1):
            if (state.grid[row_pac][col_pac - k] == "#"):
                break
            else:
                result.append((row_pac, col_pac - k))
        
        # Down move
        for k in range(1, nbRows - row_pac):
            if (state.grid[row_pac + k][col_pac] == "#"):
                break
            else:
                result.append((row_pac + k, col_pac))
        
        # Up move
        for k in range(1, row_pac + 1):
            if (state.grid[row_pac - k][col_pac] == "#"):
                break
            else:
                result.append((row_pac - k, col_pac))
            
        return result

    def result(self, state, action):
        """Apply action and return the new state."""
        
        newX, newY = action
        row_pac, col_pac = state.pos_pacman
        new_answer = state.answer

        # Decrease the number of remaining fruits if a new furit is eaten.
        if state.grid[newX][newY] == "F":
            new_answer -= 1
        
        # Create the new grid by replacing the old position of the pacman by a dot and the new position by the pacman.
        new_grid = []
        for i, row in enumerate(state.grid):
            if i != newX and i != row_pac:
                new_grid.append(row)
            else:
                new_row = list(row)
                if i == newX:
                    new_row[newY] = "P"
                if i == row_pac:
                    new_row[col_pac] = "."
                new_grid.append(tuple(new_row))

        # Create the new move name.
        move = "Move to ({}, {})".format(newX, newY)
        if new_answer == 0:
            move += " Goal State"

        return State(state.shape, tuple(new_grid), new_answer, move, action)

    def goal_test(self, state):
        """Return True if all fruits have been collected."""
        return state.answer == 0


class State:
    """
    Represents a state of the Pacman problem.

    Attributes:
        shape: Grid dimensions (rows, cols)
        grid: 2D tuple of the grid
        answer: Number of remaining fruits
        move: Description of the move that led to this state
        pos_pacman: Pacman's position (row, col)
    """

    def __init__(self, shape, grid, answer=None, move="Init", pos_pacman=None):
        self.shape = shape
        self.answer = answer
        self.grid = grid
        self.move = move

        # Cache Pacman's position for efficiency
        self.pos_pacman = pos_pacman
        if pos_pacman is None:
            for i, row in enumerate(grid):
                for j, cell in enumerate(row):
                    if cell == "P":
                        self.pos_pacman = (i, j)
                        break
                if self.pos_pacman is not None:
                    break

    def __str__(self):
        """Return string representation of the state."""
        lines = [self.move]
        lines.extend("".join(line) for line in self.grid)
        return "\n".join(lines) + "\n"

    def __hash__(self):
        return hash(self.grid)

    def __eq__(self, other):
        return (
            isinstance(other, State)
            and self.grid == other.grid
            and self.answer == other.answer
        )


def read_instance_file(filepath):
    """
    Read an instance file and parse the grid.

    Returns:
        tuple: (shape, grid, fruit_count)
    """
    with open(filepath) as fd:
        lines = fd.read().splitlines()
    shape_x, shape_y = tuple(map(int, lines[0].split()))
    initial_grid = [tuple(row) for row in lines[1:1 + shape_x]]
    initial_fruit_count = sum(row.count('F') for row in initial_grid)

    return (shape_x, shape_y), initial_grid, initial_fruit_count


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python pacman.py <instance_file>")
        sys.exit(1)

    filepath = sys.argv[1]

    # Parse instance file
    shape, initial_grid, initial_fruit_count = read_instance_file(filepath)
    init_state = State(shape, tuple(initial_grid), initial_fruit_count, "Init")
    problem = Pacman(init_state)

    # Run search algorithm
    start_timer = time.perf_counter()
    node, nb_explored, remaining_nodes = breadth_first_graph_search(problem)
    end_timer = time.perf_counter()

    # Alternative algorithms (uncomment to use):
    # node, nb_explored, remaining_nodes = depth_first_graph_search(problem)
    # node, nb_explored, remaining_nodes = breadth_first_tree_search(problem)
    # node, nb_explored, remaining_nodes = iterative_deepening_search(problem)

    # Print solution path
    path = node.path()
    for n in path:
        print(n.state)

    # Print statistics
    print(f"* Execution time:\t {end_timer - start_timer}")
    print(f"* Path cost to goal:\t {node.depth} moves")
    print(f"* # Nodes explored:\t {nb_explored}")
    print(f"* Queue size at goal:\t {remaining_nodes}")