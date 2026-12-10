import time
import game_rules

# ---------------------------------------------------------------------------
# Node counter (used by the benchmark to compare Minimax vs Alpha-Beta)
# ---------------------------------------------------------------------------
NODES = 0


def reset_nodes():
    global NODES
    NODES = 0


# ---------------------------------------------------------------------------
# HEURISTIC 1: Sequence & Blocking
# ---------------------------------------------------------------------------
def evaluate_sequence(count, blocks):
    if count >= 5:
        return 10000000
    if blocks == 0:
        if count == 4:
            return 100000
        if count == 3:
            return 10000
        if count == 2:
            return 100
    elif blocks == 1:
        if count == 4:
            return 10000
        if count == 3:
            return 1000
        if count == 2:
            return 10
    return 0


def evaluate_board_v1(board, player):
    """Heuristic 1: scores every run of stones on the board (rows, cols, both diagonals)."""
    total_score = 0
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    n = len(board)

    for r in range(n):
        for c in range(n):
            if board[r][c] == '.':
                continue
            piece = board[r][c]

            for dr, dc in directions:
                pr, pc = r - dr, c - dc
                if 0 <= pr < n and 0 <= pc < n and board[pr][pc] == piece:
                    continue

                count = 0
                blocks = 0
                tr, tc = r, c
                while 0 <= tr < n and 0 <= tc < n and board[tr][tc] == piece:
                    count += 1
                    tr += dr
                    tc += dc

                if not (0 <= tr < n and 0 <= tc < n) or board[tr][tc] != '.':
                    blocks += 1
                if not (0 <= pr < n and 0 <= pc < n) or board[pr][pc] != '.':
                    blocks += 1

                score = evaluate_sequence(count, blocks)
                if piece == player:
                    total_score += score
                else:
                    total_score -= score * 1.2

    return total_score


# ---------------------------------------------------------------------------
# HEURISTIC 2: Positional / Centre control (independent of V1)
# ---------------------------------------------------------------------------
def evaluate_board_v2(board, player):
    """Heuristic 2: values how close stones are to the centre and how well they connect."""
    n = len(board)
    center = (n - 1) / 2
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    score = 0

    for r in range(n):
        for c in range(n):
            piece = board[r][c]
            if piece == '.':
                continue

            dist = max(abs(r - center), abs(c - center))
            weight = (center - dist + 1) * 10
            sign = 1 if piece == player else -1
            score += sign * weight

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and board[nr][nc] == piece:
                    score += sign * 15

    return score


# ---------------------------------------------------------------------------
# ALGORITHM 1: Standard Minimax (no pruning)
# ---------------------------------------------------------------------------
def minimax_search(board, depth, max_depth, is_maximizing, ai, human, heuristic_func):
    global NODES
    NODES += 1

    result = game_rules.check_winner(board)
    if result == ai:
        return 10000000 - depth
    if result == human:
        return -10000000 + depth
    if result == 'tie':
        return 0

    if depth == max_depth:
        return heuristic_func(board, ai)

    possible_moves = game_rules.get_valid_moves(board)

    if is_maximizing:
        best_score = -float('inf')
        for r, c in possible_moves:
            board[r][c] = ai
            score = minimax_search(board, depth + 1, max_depth, False, ai, human, heuristic_func)
            board[r][c] = '.'
            if score > best_score:
                best_score = score
        return best_score

    best_score = float('inf')
    for r, c in possible_moves:
        board[r][c] = human
        score = minimax_search(board, depth + 1, max_depth, True, ai, human, heuristic_func)
        board[r][c] = '.'
        if score < best_score:
            best_score = score
    return best_score


# ---------------------------------------------------------------------------
# ALGORITHM 2: Minimax with Alpha-Beta pruning
# ---------------------------------------------------------------------------
def alpha_beta_search(board, depth, max_depth, alpha, beta, is_maximizing, ai, human, heuristic_func):
    global NODES
    NODES += 1

    result = game_rules.check_winner(board)
    if result == ai:
        return 10000000 - depth
    if result == human:
        return -10000000 + depth
    if result == 'tie':
        return 0

    if depth == max_depth:
        return heuristic_func(board, ai)

    possible_moves = game_rules.get_valid_moves(board)

    if is_maximizing:
        best_score = -float('inf')
        for r, c in possible_moves:
            board[r][c] = ai
            score = alpha_beta_search(board, depth + 1, max_depth, alpha, beta, False, ai, human, heuristic_func)
            board[r][c] = '.'
            if score > best_score:
                best_score = score
            if best_score > alpha:
                alpha = best_score
            if beta <= alpha:
                break
        return best_score

    best_score = float('inf')
    for r, c in possible_moves:
        board[r][c] = human
        score = alpha_beta_search(board, depth + 1, max_depth, alpha, beta, True, ai, human, heuristic_func)
        board[r][c] = '.'
        if score < best_score:
            best_score = score
        if best_score < beta:
            beta = best_score
        if beta <= alpha:
            break
    return best_score


# ---------------------------------------------------------------------------
# MAIN MOVE SELECTION
# ---------------------------------------------------------------------------
def best_move(board, max_depth, ai, human, use_alpha_beta=True, heuristic_id=1, verbose=True):
    """Returns (move, duration_seconds, nodes_visited)."""
    reset_nodes()
    start_time = time.time()

    if heuristic_id == 2:
        heuristic_func = evaluate_board_v2
        h_name = 'Positional (V2)'
    else:
        heuristic_func = evaluate_board_v1
        h_name = 'Sequence (V1)'

    algo_name = 'Alpha-Beta' if use_alpha_beta else 'Standard Minimax'
    if verbose:
        print('\n[AI Search] Algo: %s | Heuristic: %s | Depth: %d' % (algo_name, h_name, max_depth))

    possible_moves = game_rules.get_valid_moves(board)
    board_size = len(board)
    center = (board_size - 1) // 2
    possible_moves.sort(key=lambda m: abs(m[0] - center) + abs(m[1] - center))

    best_score = -float('inf')
    move = None
    alpha = -float('inf')

    for r, c in possible_moves:
        board[r][c] = ai
        if use_alpha_beta:
            score = alpha_beta_search(board, 1, max_depth, alpha, float('inf'), False, ai, human, heuristic_func)
        else:
            score = minimax_search(board, 1, max_depth, False, ai, human, heuristic_func)
        board[r][c] = '.'

        if score > best_score:
            best_score = score
            move = (r, c)
        if score > alpha:
            alpha = score

    duration = time.time() - start_time

    if verbose:
        print('[AI Result] Move: %s | Time: %.4fs | Nodes: %d | Score: %s'
              % (move, duration, NODES, best_score))

    return move, duration, NODES
