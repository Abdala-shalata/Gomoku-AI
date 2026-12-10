# Gomoku AI

AI course project: a Gomoku (five in a row) game with an AI opponent built on
Minimax search and Alpha-Beta pruning, with a graphical interface made in tkinter.

## What the AI does

- **Minimax** with a configurable search depth.
- **Alpha-Beta pruning** on top of Minimax, which cuts the branches that cannot
  change the result.
- **Two heuristic functions**:
  - H1 (Sequence): scores runs of stones and how many ends of the run are blocked.
  - H2 (Positional): scores distance from the centre and how well stones connect.
- **Difficulty levels**: Easy (depth 1), Medium (2), Hard (3), Expert (4).
- **Board sizes**: 15x15, 17x17 and 19x19.
- After every AI move the game shows the search time and the number of visited nodes.

## Files

```
main.py           entry point, opens the settings window then the game
game_rules.py     win detection and move generation
ai.py             heuristics, Minimax, Alpha-Beta, move selection
gui/settings.py   settings window (board size, difficulty, algorithm, heuristic)
gui/board.py      game window and board drawing
benchmark.py      compares Minimax against Alpha-Beta
```

## How to run

```
python main.py
```

Pick the board size, difficulty, algorithm and heuristic, then press Start Experiment.

To reproduce the comparison numbers:

```
python benchmark.py
```

## Benchmark results

Test position: 15x15 board with 10 stones on it (24 legal moves).

| Heuristic | Algorithm | Depth | Time (s) | Nodes | Speed-up |
|---|---|---|---|---|---|
| H1 | Minimax | 1 | 0.0040 | 24 | - |
| H1 | Alpha-Beta | 1 | 0.0030 | 24 | 1.00x |
| H1 | Minimax | 2 | 0.1050 | 646 | - |
| H1 | Alpha-Beta | 2 | 0.0590 | 469 | 1.38x |
| H1 | Minimax | 3 | 2.9333 | 17948 | - |
| H1 | Alpha-Beta | 3 | 0.6850 | 4548 | 3.95x |
| H2 | Minimax | 1 | 0.0040 | 24 | - |
| H2 | Alpha-Beta | 1 | 0.0030 | 24 | 1.00x |
| H2 | Minimax | 2 | 0.0630 | 646 | - |
| H2 | Alpha-Beta | 2 | 0.0100 | 108 | 5.98x |
| H2 | Minimax | 3 | 1.8671 | 17948 | - |
| H2 | Alpha-Beta | 3 | 0.2100 | 2282 | 7.87x |

### What the numbers show

1. At depth 1 there is no difference, because the tree is only one level deep and
   there is nothing to prune.
2. The deeper the search, the bigger the gain from Alpha-Beta: 1.38x fewer nodes
   at depth 2, and 3.95x fewer at depth 3 with H1.
3. Alpha-Beta with H2 prunes the most (7.87x fewer nodes than plain Minimax),
   because the positional evaluation produces more clearly separated scores, so
   more branches can be cut.
4. Standard Minimax at depth 4 on a 15x15 board takes too long to be playable, so
   the Expert level is meant to be played with Alpha-Beta.

## Notes

- The AI runs in a background thread, so the window stays responsive while it thinks.
- A run of five or more stones in a row wins the game.
