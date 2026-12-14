import math


def check_winner(board):
    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),  
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),  
        (0, 4, 8),
        (2, 4, 6),  
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return "Draw" if " " not in board else None


def minimax(board, is_maximizing):
    result = check_winner(board)
    if result == "O":
        return 1
    if result == "X":
        return -1
    if result == "Draw":
        return 0

    best_score = -math.inf if is_maximizing else math.inf
    for i in range(9):
        if board[i] == " ":
            board[i] = "O" if is_maximizing else "X"
            score = minimax(board, not is_maximizing)
            board[i] = " "
            best_score = (
                max(score, best_score)
                if is_maximizing
                else min(score, best_score)
            )
    return best_score


def best_move(board):
    best_score, move = -math.inf, -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move



sample_board = ["X", "O", "X", " ", "X", " ", " ", " ", "O"]
print("Best move index for O:", best_move(sample_board))
