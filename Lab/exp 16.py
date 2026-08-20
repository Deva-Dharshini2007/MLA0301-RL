import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

episodes = 100
rewards = []
stability = []

position = 0.0
learning_rate = 0.05

for episode in range(episodes):
    position = np.random.uniform(-1, 1)
    total_reward = 0

    for step in range(50):
        action = -position + np.random.normal(0, 0.1)

        position += action * learning_rate

        reward = 1 - abs(position)
        total_reward += reward

    rewards.append(total_reward)
    stability.append(abs(position))

plt.figure(figsize=(8, 5))
plt.plot(rewards)
plt.title("Policy Gradient Lane Keeping Performance")
plt.xlabel("Episode")
plt.ylabel("Total Reward")
plt.grid()
plt.show()

print("Final Lane Position:", round(position, 3))
print("Driving Stability:", round(1 - stability[-1], 3))