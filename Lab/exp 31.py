import numpy as np
import random

# 0 = empty
# 1 = AI
# -1 = opponent

def available_moves(board):
    return [i for i in range(9) if board[i] == 0]


def check_winner(board):

    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combo in winning_combinations:

        if board[combo[0]] != 0 and \
           board[combo[0]] == board[combo[1]] and \
           board[combo[1]] == board[combo[2]]:

            return board[combo[0]]

    if 0 not in board:
        return 0

    return None


def get_state(board):
    return tuple(board)


# SARSA Q-table
Q = {}

alpha = 0.1
gamma = 0.9
epsilon = 0.2


def get_q(state, action):

    if state not in Q:
        Q[state] = np.zeros(9)

    return Q[state][action]


def choose_action(state, board):

    moves = available_moves(board)

    if random.random() < epsilon:
        return random.choice(moves)

    if state not in Q:
        Q[state] = np.zeros(9)

    values = Q[state]

    best_move = max(moves, key=lambda x: values[x])

    return best_move


episodes = 5000

wins = 0
losses = 0
draws = 0


for episode in range(episodes):

    board = [0] * 9

    state = get_state(board)

    action = choose_action(state, board)

    while True:

        board[action] = 1

        result = check_winner(board)

        if result == 1:

            reward = 10
            Q[state][action] += alpha * (
                reward - Q[state][action]
            )

            wins += 1
            break

        if result == 0:

            reward = 1
            Q[state][action] += alpha * (
                reward - Q[state][action]
            )

            draws += 1
            break

        # Random opponent move
        opponent_action = random.choice(
            available_moves(board)
        )

        board[opponent_action] = -1

        result = check_winner(board)

        if result == -1:

            reward = -10

            Q[state][action] += alpha * (
                reward - Q[state][action]
            )

            losses += 1
            break

        next_state = get_state(board)

        next_action = choose_action(
            next_state,
            board
        )

        reward = 0

        # SARSA Update
        Q[state][action] += alpha * (
            reward
            + gamma * get_q(next_state, next_action)
            - Q[state][action]
        )

        state = next_state
        action = next_action


print("SARSA Training Completed!")

print("\nResults:")
print("Wins:", wins)
print("Losses:", losses)
print("Draws:", draws)

print("\nWin Rate:",
      round(wins / episodes * 100, 2),
      "%")