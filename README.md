# Maze Solver

A collection of maze-solving algorithms implemented in Python using the [pyamaze](https://github.com/MAN1986/pyamaze) library. The project visualizes how different search and reinforcement learning algorithms explore and solve randomly generated mazes.

## Algorithms

| File | Algorithm | Type | Guarantees Shortest Path |
|---|---|---|---|
| `BFS_algorithm.py` | Breadth-First Search | Graph Search | Yes |
| `DFS_algorithm.py` | Depth-First Search | Graph Search | No |
| `A_STAR_algorithm.py` | A* (Manhattan heuristic) | Informed Search | Yes |
| `Value_Iteration.py` | Value Iteration | MDP / RL | Yes |
| `Policy_iteration.py` | Policy Iteration | MDP / RL | Yes |

## Requirements

- Python 3.x
- `pyamaze` — bundled as `pyamaze.py` (no separate install needed)
- `tkinter` — included with standard Python installations

No additional pip installs required.

## Usage

Run any algorithm script directly:

```bash
python BFS_algorithm.py
python DFS_algorithm.py
python A_STAR_algorithm.py
python Value_Iteration.py
python Policy_iteration.py
```

Each script opens a visual window showing:
- The maze being explored (green agent)
- The path being backtracked (cyan agent)
- The final solution path (arrow agent)
- Timing and path length statistics

## How It Works

The maze is generated using `pyamaze` and represented as a grid where each cell tracks which of its four walls (E/W/N/S) are open. The goal is always cell `(1,1)` (top-left) and the start is `(rows, cols)` (bottom-right).

**Search algorithms** (BFS, DFS, A*) explore the graph from start to goal and backtrack the solution path.

**MDP algorithms** (Value Iteration, Policy Iteration) compute an optimal policy across all states using a reward of `-1` per step and a discount factor of `0.99`, then follow the policy from start to goal.
