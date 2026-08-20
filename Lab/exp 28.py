import numpy as np

rows = 5
cols = 5

goal = (4, 4)

obstacles = [
    (1, 1),
    (2, 2),
    (3, 1)
]

actions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

V = np.zeros((rows, cols))

gamma = 0.9


def valid(state):

    row, col = state

    return (
        0 <= row < rows
        and 0 <= col < cols
        and state not in obstacles
    )


for iteration in range(100):

    new_V = V.copy()

    for row in range(rows):

        for col in range(cols):

            state = (row, col)

            if state in obstacles:
                continue

            if state == goal:
                new_V[row, col] = 100
                continue

            values = []

            for action in actions:

                next_state = (
                    row + action[0],
                    col + action[1]
                )

                if valid(next_state):

                    reward = -1

                    value = (
                        reward
                        + gamma
                        * V[next_state]
                    )

                    values.append(value)

            if values:
                new_V[state] = max(values)

    V = new_V


print("Optimal State Value Function:\n")

print(np.round(V, 2))