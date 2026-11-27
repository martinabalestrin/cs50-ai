"""
Tic Tac Toe Player
"""

import math
import copy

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

    empty_spaces = 0
    for line in board:
        empty_spaces += line.count(EMPTY)

    if empty_spaces % 2 != 0:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

    possible_actions = set()

    for i in range(3):
        for j in range(3):
            if board[i][j] is EMPTY:
                possible_actions.add((i, j))

    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action

    # se for fora do limite
    if not (0 <= i <= 2 and 0 <= j <= 2):
        raise Exception

    # se a casa estiver ocupada
    if board[i][j] is not None:
        raise Exception

    board_with_move = copy.deepcopy(board)
    board_with_move[action[0]][action[1]] = player(board_with_move)

    return board_with_move


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """

    # Tests win in a line
    for line in board:
        if (
            line[0] is not EMPTY
            and line[0] == line[1] == line[2]
        ):
            return line[0]

    # Tests win in a column
    for column in range(3):
        if (
            board[0][column] is not EMPTY
            and board[0][column] == board[1][column] == board[2][column]
        ):
            return board[0][column]

    # Tests in diagonal
    middle = board[1][1]
    if (
        middle is not EMPTY
        and board[0][0] == middle == board[2][2]
    ):
        return middle

    if (
        middle is not EMPTY
        and board[0][2] == middle == board[2][0]
    ):
        return middle

    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) != None:
        return True

    for line in board:
        for column in line:
            if column is EMPTY:
                return False

    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    result = winner(board)
    if result == X:
        return 1
    if result == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    if player(board) == X:
        score = -1
    else:
        score = 1

    optimal_action = EMPTY

    for action in actions(board):
        board_with_move = result(board, action)

        if player(board) == X:
            board_score = min_value(board_with_move)
            if board_score >= score:
                score = board_score
                optimal_action = action
        else:
            board_score = max_value(board_with_move)
            if board_score <= score:
                score = board_score
                optimal_action = action

    return optimal_action


def max_value(board):
    """
    Returns the optimal decision for player X
    """
    if terminal(board):
        return utility(board)

    highest_score = -1
    for action in actions(board):
        min = min_value(result(board, action))
        if min > highest_score:
            highest_score = min

    return highest_score


def min_value(board):
    """
    Returns the optimal decision for player O
    """
    if terminal(board):
        return utility(board)

    lowest_score = 1
    for action in actions(board):
        max = max_value(result(board, action))
        if max < lowest_score:
            lowest_score = max

    return lowest_score
