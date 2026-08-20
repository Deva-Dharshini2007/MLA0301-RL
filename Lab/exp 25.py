import numpy as np
import random
import matplotlib.pyplot as plt

true_ctr = [0.10, 0.15, 0.25]

ads = 3
steps = 1000


# Epsilon Greedy
def epsilon_greedy():

    counts = np.zeros(ads)
    rewards = np.zeros(ads)

    ctr_history = []

    for t in range(steps):

        epsilon = 0.1

        if random.random() < epsilon:
            ad = random.randint(0, ads - 1)
        else:
            ad = np.argmax(
                rewards / np.maximum(counts, 1)
            )

        reward = 1 if random.random() < true_ctr[ad] else 0

        counts[ad] += 1
        rewards[ad] += reward

        ctr_history.append(
            np.sum(rewards) / np.sum(counts)
        )

    return ctr_history


history = epsilon_greedy()

print("Final CTR:", round(history[-1], 3))

plt.plot(history)

plt.title("Epsilon-Greedy Advertisement CTR")
plt.xlabel("Time")
plt.ylabel("Click Through Rate")

plt.grid()
plt.show()