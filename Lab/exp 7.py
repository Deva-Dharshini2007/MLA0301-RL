import numpy as np

states = 5

gamma = 0.9

reward = [-1, -1, -1, -1, 100]

V = np.zeros(states)

for iteration in range(50):

    new_V = V.copy()

    for s in range(states - 1):

        new_V[s] = reward[s] + gamma * max(V[s + 1], V[s])

    V = new_V

print("Optimal State Values")

for i in range(states):
    print("State", i, "=", round(V[i],2))