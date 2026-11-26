"""
Tic Tac Toe Player

Implements an optimal Tic Tac Toe player using minimax with alpha-beta pruning.
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """Return the starting 3x3 board."""
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """Return the player who has the next turn."""
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    return X if x_count == o_count else O


def actions(board):
    """Return the set of all available (row, column) moves."""
    return {
        (i, j)
        for i in range(3)
        for j in range(3)
        if board[i][j] is EMPTY
    }


def result(board, action):
    """
    Return a new board after the current player makes action.

    Raise ValueError if the action is invalid or the cell is occupied.
    The original board is not modified.
    """
    if terminal(board):
        raise ValueError("Cannot make a move on a terminal board.")

    if (not isinstance(action, tuple) or len(action) != 2
            or not all(isinstance(v, int) for v in action)):
        raise ValueError("Action must be a pair of integers.")

    i, j = action
    if i not in range(3) or j not in range(3):
        raise ValueError("Action is outside the board.")

    if board[i][j] is not EMPTY:
        raise ValueError("Cell is already occupied.")

    new_board = [row.copy() for row in board]
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """Return the winner (X or O), if any."""
    for i in range(3):
        if board[i][0] is not EMPTY and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]
        if board[0][i] is not EMPTY and board[0][i] == board[1][i] == board[2][i]:
            return board[0][i]

    if board[0][0] is not EMPTY and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]

    if board[0][2] is not EMPTY and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    return None


def terminal(board):
    """Return True if the game is over, otherwise False."""
    return winner(board) is not None or all(
        cell is not EMPTY for row in board for cell in row
    )


def utility(board):
    """Return 1 if X won, -1 if O won, and 0 otherwise."""
    game_winner = winner(board)
    if game_winner == X:
        return 1
    if game_winner == O:
        return -1
    return 0


def max_value(board, alpha, beta):
    """Return the best achievable utility for X."""
    if terminal(board):
        return utility(board)

    value = -math.inf
    for action in actions(board):
        value = max(value, min_value(result(board, action), alpha, beta))
        alpha = max(alpha, value)
        if alpha >= beta:
            break
    return value


def min_value(board, alpha, beta):
    """Return the best achievable utility for O."""
    if terminal(board):
        return utility(board)

    value = math.inf
    for action in actions(board):
        value = min(value, max_value(result(board, action), alpha, beta))
        beta = min(beta, value)
        if alpha >= beta:
            break
    return value


def minimax(board):
    """Return the optimal action for the current player, or None if terminal."""
    if terminal(board):
        return None

    best_action = None

    if player(board) == X:
        best_value = -math.inf
        for action in actions(board):
            value = min_value(result(board, action), -math.inf, math.inf)
            if value > best_value:
                best_value = value
                best_action = action
    else:
        best_value = math.inf
        for action in actions(board):
            value = max_value(result(board, action), -math.inf, math.inf)
            if value < best_value:
                best_value = value
                best_action = action

    return best_action
