import numpy as np
import random

grid_size = 5

start = (0, 0)
goal = (4, 4)
ghost = (2, 2)

q_table = np.zeros((grid_size, grid_size, 4))

actions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

alpha = 0.1
gamma = 0.9
epsilon = 0.2

for episode in range(1000):

    state = start

    for step in range(100):

        row, col = state

        if random.random() < epsilon:
            action_index = random.randint(0, 3)
        else:
            action_index = np.argmax(q_table[row, col])

        action = actions[action_index]

        new_row = max(0, min(grid_size - 1, row + action[0]))
        new_col = max(0, min(grid_size - 1, col + action[1]))

        next_state = (new_row, new_col)

        reward = -1

        if next_state == ghost:
            reward = -100

        if next_state == goal:
            reward = 100

        q_table[row, col, action_index] += alpha * (
            reward
            + gamma * np.max(q_table[new_row, new_col])
            - q_table[row, col, action_index]
        )

        state = next_state

        if state == goal or state == ghost:
            break

print("Training Completed!")

# Find learned path
state = start
path = [state]

for _ in range(20):

    row, col = state

    action_index = np.argmax(q_table[row, col])

    action = actions[action_index]

    state = (
        max(0, min(grid_size - 1, row + action[0])),
        max(0, min(grid_size - 1, col + action[1]))
    )

    path.append(state)

    if state == goal:
        break

print("Optimal Path:")
print(path)