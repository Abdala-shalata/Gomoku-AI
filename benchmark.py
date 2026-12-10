"""Compares Standard Minimax against Alpha-Beta Pruning (time + visited nodes).

Run:  python benchmark.py
"""
import time
import game_rules
import ai

AI = 'x'
HUMAN = 'o'


def build_test_board(size=15):
    """A small mid-game position so the search has realistic work to do."""
    board = [['.' for _ in range(size)] for _ in range(size)]
    stones = [
        (7, 7, AI), (7, 8, HUMAN), (8, 8, AI), (6, 6, HUMAN),
        (6, 7, AI), (8, 6, HUMAN), (9, 9, AI), (5, 5, HUMAN),
        (7, 6, AI), (8, 7, HUMAN),
    ]
    for r, c, p in stones:
        board[r][c] = p
    return board


def run_one(depth, use_alpha_beta, heuristic_id, board):
    work = [row[:] for row in board]
    move, duration, nodes = ai.best_move(
        work, depth, AI, HUMAN,
        use_alpha_beta=use_alpha_beta,
        heuristic_id=heuristic_id,
        verbose=False,
    )
    return move, duration, nodes


def main():
    board = build_test_board()
    print('Board: %dx%d | valid moves: %d' % (len(board), len(board), len(game_rules.get_valid_moves(board))))
    print('')

    header = '%-8s %-10s %-6s %-14s %-12s %-8s' % ('Heuristic', 'Algorithm', 'Depth', 'Time (s)', 'Nodes', 'Speed-up')
    print(header)
    print('-' * len(header))

    for heuristic_id in (1, 2):
        for depth in (1, 2, 3):
            _, t_min, n_min = run_one(depth, False, heuristic_id, board)
            _, t_ab, n_ab = run_one(depth, True, heuristic_id, board)
            speed = (n_min / n_ab) if n_ab else 0
            print('%-8s %-10s %-6d %-14.4f %-12d %-8s' % ('H%d' % heuristic_id, 'Minimax', depth, t_min, n_min, '-'))
            print('%-8s %-10s %-6d %-14.4f %-12d %-8s' % ('H%d' % heuristic_id, 'AlphaBeta', depth, t_ab, n_ab, '%.2fx' % speed))
        print('')

    print('Note: Standard Minimax at depth 4 is too slow on a 15x15 board,')
    print('so Alpha-Beta is the only one usable at the higher difficulty levels.')


if __name__ == '__main__':
    main()
