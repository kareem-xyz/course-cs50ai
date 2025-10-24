"""
Tic Tac Toe Player
"""

from copy import deepcopy
import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Notice that
    # X is the player whenever the number of empty spots is ODD
    # O is the player whenever the number of empty spots is EVEN
    count = sum(spot == EMPTY for row in board for spot in row)
    if count % 2 != 0:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    acts = set()
    for i, row in enumerate(board):
        for j, spot in enumerate(row):
            if spot == EMPTY:
                acts.add((i, j))
    return acts


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action
    
    if not (board[i][j] == EMPTY and (0 <= i <= 2) and (0 <= j <= 2)):
        raise Exception
    p = player(board)
    temp = deepcopy(board)
    temp[i][j] = p
    
    return temp


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    lines = [
        # Rows
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        # Columns
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        # Diagonals
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]]
    ]
    for line in lines:
        if line[0] != EMPTY and all(spot == line[0] for spot in line):
            return line[0]  # the winning player
    return EMPTY


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    over = all(spot != EMPTY for row in board for spot in row)
    if over:
        return over
    
    return winner(board) != EMPTY


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X:
        return 1
    if winner(board) == O:
        return -1
    return 0
    

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    scores = []
    acts = list(actions(board))
    if terminal(board):
        return None
    
    if player(board) == X:
        for a in acts:
            v = min_value(result(board, a))
            scores.append(v)
        
        i = scores.index(max(scores))
        return acts[i]
    
    elif player(board) == O:
        # Find lowest value
        for a in acts:
            v = max_value(result(board, a))
            scores.append(v)
        
        i = scores.index(min(scores))
        return acts[i]


def max_value(state):
    v = -999
    
    if terminal(state):
        return utility(state)

    for action in actions(state):
        v = max(v, min_value(result(state, action)))
    return v


def min_value(state):
    v = 999
    
    if terminal(state):
        return utility(state)

    for action in actions(state):
        v = min(v, max_value(result(state, action)))
    return v