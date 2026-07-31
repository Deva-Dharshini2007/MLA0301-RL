import random
import numpy as np

k = 5

epsilon = 0.1

true_rewards = [1.2, 2.5, 0.8, 3.5, 2.0]

Q = [0] * k

N = [0] * k

steps = 1000

for step in range(steps):

    if random.random() < epsilon:
        action = random.randint(0, k - 1)
    else:
        action = np.argmax(Q)

    reward = np.random.normal(true_rewards[action], 1)

    N[action] += 1

    Q[action] = Q[action] + (reward - Q[action]) / N[action]

print("Estimated Rewards")

for i in range(k):
    print("Ad", i + 1, ":", round(Q[i],2))

print("Best Advertisement =", np.argmax(Q) + 1)