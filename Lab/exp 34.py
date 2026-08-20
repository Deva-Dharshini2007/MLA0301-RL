import numpy as np
import random
import matplotlib.pyplot as plt

target_temperature = 24

temperature = 30

temperatures = []
rewards = []

for episode in range(100):

    action = random.choice([
        "COOL",
        "HEAT",
        "KEEP"
    ])

    if action == "COOL":

        temperature -= random.uniform(0.5, 2)

    elif action == "HEAT":

        temperature += random.uniform(0.5, 2)

    # Energy penalty
    energy_cost = 1 if action != "KEEP" else 0

    comfort_error = abs(
        temperature - target_temperature
    )

    reward = -comfort_error - energy_cost

    temperatures.append(temperature)
    rewards.append(reward)

    print(
        "Episode:", episode + 1,
        "| Action:", action,
        "| Temperature:",
        round(temperature, 2),
        "| Reward:",
        round(reward, 2)
    )


plt.figure(figsize=(8, 5))

plt.plot(temperatures)

plt.axhline(
    target_temperature,
    linestyle="--",
    label="Target Temperature"
)

plt.title("Smart Home Temperature Control")

plt.xlabel("Episode")
plt.ylabel("Temperature")

plt.legend()

plt.grid()

plt.show()