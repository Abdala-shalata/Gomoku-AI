"""Four board positions for the Minimax against Alpha-Beta comparison.

This is the second script used in Section 5.3 of the report. It builds four
positions, runs the same ai.best_move that the game uses on each of them, and
prints one row per position and algorithm.

Run:  python3 positions.py
"""
import time

import ai
import game_rules

SIZE = 15
AI = 'x'
HUMAN = 'o'
DEPTH = 3
HEURISTIC = 1

POSITIONS = {
    'opening': [
        (7, 7, 'x'), (7, 8, 'o'),
    ],
    'midgame': [
        (7, 7, 'x'), (8, 8, 'x'), (6, 7, 'x'),
        (7, 6, 'x'), (8, 6, 'x'), (9, 9, 'x'),
        (6, 9, 'x'), (7, 8, 'o'), (6, 6, 'o'),
        (8, 7, 'o'), (5, 5, 'o'), (9, 7, 'o'),
        (6, 8, 'o'), (9, 8, 'o'),
    ],
    'near_end': [
        (3, 3, 'x'), (3, 4, 'o'), (3, 5, 'x'),
        (3, 6, 'o'), (3, 7, 'x'), (3, 9, 'o'),
        (3, 11, 'x'), (4, 3, 'o'), (4, 4, 'x'),
        (4, 8, 'o'), (4, 10, 'x'), (4, 11, 'o'),
        (5, 4, 'x'), (5, 5, 'o'), (5, 8, 'x'),
        (5, 9, 'o'), (6, 3, 'x'), (6, 11, 'o'),
        (7, 3, 'x'), (7, 6, 'o'), (7, 7, 'x'),
        (7, 8, 'o'), (7, 10, 'x'), (7, 11, 'o'),
        (8, 4, 'x'), (8, 5, 'o'), (8, 6, 'x'),
        (8, 7, 'o'), (8, 8, 'x'), (8, 9, 'o'),
        (9, 3, 'x'), (9, 5, 'o'), (9, 9, 'x'),
        (9, 10, 'o'), (9, 11, 'x'), (10, 3, 'o'),
        (10, 4, 'x'), (10, 5, 'o'), (10, 9, 'x'),
        (10, 10, 'o'), (10, 11, 'x'), (11, 3, 'o'),
        (11, 5, 'x'), (11, 6, 'o'), (11, 7, 'x'),
        (11, 10, 'o'), (11, 11, 'x'),
    ],
    'threat': [
        (7, 7, 'x'), (7, 8, 'o'), (8, 8, 'x'),
        (6, 6, 'o'), (6, 7, 'x'), (8, 6, 'o'),
        (9, 9, 'x'), (6, 10, 'x'), (10, 11, 'x'),
        (5, 9, 'o'), (6, 9, 'o'), (7, 9, 'o'),
        (8, 9, 'o'), (9, 6, 'o'),
    ],
}


def board_from(stones):
    board = [['.' for _ in range(SIZE)] for _ in range(SIZE)]
    for r, c, piece in stones:
        board[r][c] = piece
    return board


def run_one(board, use_alpha_beta):
    work = [row[:] for row in board]
    start = time.time()
    move, _, nodes = ai.best_move(
        work, DEPTH, AI, HUMAN,
        use_alpha_beta=use_alpha_beta,
        heuristic_id=HEURISTIC,
        verbose=False,
    )
    return move, time.time() - start, nodes


def main():
    print('{:<22} {:<6} {:<11} {:<10} {:<10} {:<10}'.format(
        'Position', 'Valid', 'Algorithm', 'Move', 'Time (s)', 'Nodes'))
    print('-' * 74)
    for name in ('opening', 'midgame', 'near_end', 'threat'):
        board = board_from(POSITIONS[name])
        valid = len(game_rules.get_valid_moves(board))
        for label, flag in (('Minimax', False), ('Alpha-Beta', True)):
            move, seconds, nodes = run_one(board, flag)
            print('{:<22} {:<6} {:<11} {:<10} {:<10.4f} {:<10}'.format(
                name if label == 'Minimax' else '', valid, label,
                str(move), seconds, nodes))
        print('')


if __name__ == '__main__':
    main()
