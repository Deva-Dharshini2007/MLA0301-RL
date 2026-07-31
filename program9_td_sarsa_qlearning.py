import numpy as np
import random

states = 5

actions = 2

alpha = 0.1

gamma = 0.9

epsilon = 0.1

Q = np.zeros((states, actions))

for episode in range(500):

    state = random.randint(0, states - 2)

    while state != states - 1:

        if random.random() < epsilon:
            action = random.randint(0, actions - 1)
        else:
            action = np.argmax(Q[state])

        next_state = min(state + 1, states - 1)

        reward = 100 if next_state == states - 1 else -1

        Q[state][action] += alpha * (
            reward + gamma * np.max(Q[next_state]) - Q[state][action]
        )

        state = next_state

print("Q Table")

print(Q)