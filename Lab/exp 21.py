import random
import matplotlib.pyplot as plt

energy_usage = []
rewards = []

energy = 100

for step in range(50):

    demand = random.randint(5, 20)

    # RL agent chooses energy-saving action
    action = random.choice(["Save", "Normal"])

    if action == "Save":
        used = demand * 0.7
    else:
        used = demand

    energy -= used

    reward = -used

    energy_usage.append(used)
    rewards.append(reward)

    if energy <= 0:
        energy = 100

print("Average Energy Usage:", round(sum(energy_usage) / len(energy_usage), 2))

plt.figure(figsize=(8, 5))
plt.plot(energy_usage)
plt.title("RL-Based Smart Energy Consumption")
plt.xlabel("Time Step")
plt.ylabel("Energy Used")
plt.grid()
plt.show()