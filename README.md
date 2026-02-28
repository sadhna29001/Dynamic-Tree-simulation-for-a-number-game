# Number Battle Tree Game

This Python project implements a dynamic tree simulation for a number-based game.
Each node holds an integer value, can have children, and supports merging and
subtree sum queries. The `NumberBattleGame` class provides a lightweight game
interface to manipulate the tree.

## Features

- Add numbered nodes under a parent
- Merge sibling nodes into a single node
- Query sums of any subtree

## Project Structure

```
.
├── tree_game/        # package containing core logic
│   ├── __init__.py
│   ├── tree.py       # Node and tree operations
│   └── game.py       # Game-specific interface
├── tests/            # pytest unit tests
├── main.py           # simple demonstration script
└── README.md         # this file
```

## Getting Started

1. Create a virtual environment and install pytest:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install pytest
   ```
2. Run tests:
   ```bash
   pytest
   ```
3. Execute demo:
   ```bash
   python main.py
   ```

## Next Steps

- Enhance game rules (player turns, scoring, etc.)
- Add CLI or GUI for interactive play
- Persist trees, support save/load
