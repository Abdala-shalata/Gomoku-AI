def check_winner(board):
    """Returns the winning player ('x' or 'o'), 'tie' if the board is full, or None."""
    size = len(board)
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for row in range(size):
        for col in range(size):
            p = board[row][col]
            if p == '.':
                continue

            for dr, dc in directions:
                # Only start counting from the beginning of a run
                pr, pc = row - dr, col - dc
                if 0 <= pr < size and 0 <= pc < size and board[pr][pc] == p:
                    continue

                count = 0
                tr, tc = row, col
                while 0 <= tr < size and 0 <= tc < size and board[tr][tc] == p:
                    count += 1
                    tr += dr
                    tc += dc

                if count >= 5:
                    return p

    for row in board:
        if '.' in row:
            return None
    return 'tie'


def get_valid_moves(board):
    """Returns empty cells next to an existing stone (center if the board is empty)."""
    n = len(board)
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    moves = set()
    any_stones = False

    for r in range(n):
        for c in range(n):
            if board[r][c] != '.':
                any_stones = True
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and board[nr][nc] == '.':
                        moves.add((nr, nc))

    if not any_stones:
        center = (n - 1) // 2
        return [(center, center)]

    return list(moves)
